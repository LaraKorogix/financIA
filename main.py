import telebot
import os
from dotenv import load_dotenv

import database
from agent import get_agent

load_dotenv()

CHAVE_API_TELEGRAM = os.getenv("TOKEN_TELEGRAM")

if not CHAVE_API_TELEGRAM:
    print("A chave de API do Telegram não foi encontrada. Verifique o arquivo .env.")
    exit()

# Garante que as tabelas do banco existam (igual o app.py faz no início)
database.init_db()

bot = telebot.TeleBot(CHAVE_API_TELEGRAM)


# --- COMANDO /start ---
@bot.message_handler(commands=['start'])
def mensagem_inicial(message):
    bot.reply_to(
        message,
        "Olá! 💸 Eu sou o seu assistente financeiro.\n\n"
        "Pode me falar seus ganhos e gastos em linguagem natural, por exemplo:\n"
        "• \"Gastei R$ 45 com Uber hoje\"\n"
        "• \"Recebi 1500 de um freela\"\n\n"
        "E para ver seu resumo:\n"
        "• /saldo — mostra seu balanço atual\n"
        "• /extrato — lista suas últimas transações\n\n"
        "Você também pode pedir em linguagem natural, por exemplo:\n"
        "• \"Lista meus gastos por categoria de 01/06/2026 até hoje\"\n"
        "• \"Quanto recebi este mês?\""
    )


# --- COMANDO /saldo ---
@bot.message_handler(commands=['saldo'])
def comando_saldo(message):
    usuario_id = str(message.chat.id)
    resumo = database.consultar_balanco_geral(usuario_id)
    bot.reply_to(message, resumo)


# --- COMANDO /extrato ---
@bot.message_handler(commands=['extrato'])
def comando_extrato(message):
    usuario_id = str(message.chat.id)
    transacoes = database.listar_transacoes(usuario_id)

    if not transacoes:
        bot.reply_to(message, "Você ainda não tem nenhuma transação registrada. Me conte um ganho ou gasto para começar!")
        return

    linhas = ["📒 *Suas últimas transações:*\n"]
    for t in transacoes[:20]:  # mostra no máximo as 20 mais recentes
        emoji = "🟢" if t["Tipo"] == "Receita" else "🔴"
        linhas.append(
            f"{emoji} {t['Data']} | {t['Descrição']} | "
            f"R$ {t['Valor (R$)']:.2f} | {t['Categoria']}"
        )

    bot.reply_to(message, "\n".join(linhas), parse_mode="Markdown")


# --- CONVERSA LIVRE (qualquer outra mensagem vai para o agente IA) ---
@bot.message_handler(func=lambda message: True)
def conversar_com_agente(message):
    usuario_id = str(message.chat.id)

    # Mostra "digitando..." enquanto a IA processa
    bot.send_chat_action(message.chat.id, "typing")

    try:
        # Usa o chat_id como session_id -> mesma logica do app.py,
        # mas com memoria/dados persistentes por usuario do Telegram.
        agente = get_agent(usuario_id)
        resposta = agente.run(message.text)
        texto_resposta = resposta.content
    except Exception as e:
        print(f"Erro ao processar mensagem: {e}")
        texto_resposta = "Ops, tive um problema ao processar isso. Tente novamente em instantes."

    bot.reply_to(message, texto_resposta)


print("Bot iniciado com sucesso!")
bot.infinity_polling()
