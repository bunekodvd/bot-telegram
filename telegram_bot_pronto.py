import os

TOKEN = os.getenv("8676349603:AAEVSzNOZ0N78pYkCl_byclHY7JK853g8RI")

from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ContextTypes,
    ConversationHandler,
    filters,
)

# ==============================
# 8676349603:AAEVSzNOZ0N78pYkCl_byclHY7JK853g8RI
# Exemplo: TOKEN = os.getenv("TOKEN")  # ⚠️ Nunca compartilhe seu token publicamente
# ==============================
TOKEN = "8676349603:AAEVSzNOZ0N78pYkCl_byclHY7JK853g8RI"

# ==============================
# PERSONALIZE AQUI
# ==============================
WHATSAPP_LINK = "https://wa.me/5575991714495?text=Ol%C3%A1%2C%20vim%20pelo%20bot"
NOME_MARCA = "Lumo TV"
MSG_BOAS_VINDAS = (
    f"✨ Bem-vindo à {NOME_MARCA}!

"
    "🔥 Mais de 100 clientes ativos
"
    "🚀 Qualidade alta sem travamentos
"
    "⚡ Ativação imediata

"
    "👇 Escolha uma opção abaixo"
)


PRODUTOS_TEXTO = (
    "📺 *Lumo TV - IPTV*

"
    "• Teste grátis
"
    "• Plano mensal

"
    "Qualidade alta, sem travamentos 🚀"
)

CATALOGO_ITENS = [
    {
        "nome": "Teste IPTV",
        "descricao": "Teste grátis para você avaliar a qualidade.",
        "preco": "Grátis",
    },
    {
        "nome": "Plano IPTV Mensal",
        "descricao": "Canais, filmes e séries liberados.",
        "preco": "R$ 15",
    },
]

PALAVRAS_CHAVE = {
    "preço": "Use /precos para ver a tabela de preços.",
    "preco": "Use /precos para ver a tabela de preços.",
    "valor": "Use /precos para ver a tabela de preços.",
    "teste": "Use /teste para iniciar o pedido guiado.",
    "orçamento": "Use /teste para iniciar o pedido guiado.",
    "orcamento": "Use /teste para iniciar o pedido guiado.",
    "whatsapp": "Use /whatsapp para abrir o contato direto.",
    "suporte": "Use /suporte para falar com o suporte.",
    "catálogo": "Use /catalogo para ver o catálogo completo.",
    "catalogo": "Use /catalogo para ver o catálogo completo.",
}

ADMIN_IDS = {1999652837}

PRECOS_TEXTO = (
    "💰 *Tabela de preços*

"
    "• Teste IPTV: Grátis
"
    "• Plano mensal: R$ 15

"
    "Ativação rápida e suporte incluso."
)

TESTE_TEXTO = (
    "📝 *Solicitar atendimento ou orçamento*

"
    "Envie estas informações:

"
    "Nome:
"
    "Cidade:
"
    "Serviço de interesse:
"
    "Detalhes do pedido:

"
    "Ou toque no botão do WhatsApp para falar direto."
)

SUPORTE_TEXTO = (
    "🛠 *Suporte*

"
    "Atendimento de segunda a sábado.
"
    "Para agilizar, envie seu nome e descreva o que você precisa."
)

AJUDA_TEXTO = (
    "ℹ️ *Comandos disponíveis*

"
    "/start - abre o menu principal
"
    "/produtos - mostra os serviços
"
    "/catalogo - mostra o catálogo completo
"
    "/precos - mostra a tabela de preços
"
    "/teste - inicia um pedido guiado
"
    "/whatsapp - envia o link do WhatsApp
"
    "/suporte - mostra a área de suporte
"
    "/admin - mostra painel simples do administrador"
)

NOME, CIDADE, INTERESSE, DETALHES = range(4)


def pedido_whatsapp_link(nome: str, cidade: str, interesse: str, detalhes: str) -> str:
    mensagem = (
        f"🔥 Olá! Vim pelo bot da {NOME_MARCA}.%0A%0A"
        f"👤 Nome: {nome}%0A"
        f"📍 Cidade: {cidade}%0A"
        f"📦 Interesse: {interesse}%0A"
        f"📝 Detalhes: {detalhes}%0A%0A"
        "Quero fechar agora 🚀"
    )
    numero_base = WHATSAPP_LINK.split("?")[0]
    return f"{numero_base}?text={mensagem}"


def menu_principal() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [
            InlineKeyboardButton("🔥 QUERO TESTE AGORA", callback_data="cta_teste"),
        ],
        [
            InlineKeyboardButton("💰 QUERO ASSINAR", callback_data="cta_assinar"),
        ],
        [
            InlineKeyboardButton("📦 Produtos", callback_data="produtos"),
            InlineKeyboardButton("🗂 Catálogo", callback_data="catalogo"),
        ],
        [
            InlineKeyboardButton("💰 Preços", callback_data="precos"),
            InlineKeyboardButton("📞 WhatsApp", url=WHATSAPP_LINK),
        ],
        [InlineKeyboardButton("🛠 Suporte", callback_data="suporte")],
    ])


def botao_voltar() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("⬅️ Voltar ao menu", callback_data="menu")]
    ])


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(MSG_BOAS_VINDAS, reply_markup=menu_principal())

    # ⏱️ mensagem automática (follow-up)
    async def follow_up():
        await asyncio.sleep(20)
        try:
            await context.bot.send_message(
                chat_id=update.effective_chat.id,
                text="👀 Ainda tá por aqui? Posso liberar um teste grátis agora pra você.",
                reply_markup=menu_principal(),
            )
        except:
            pass

    import asyncio
    asyncio.create_task(follow_up())


async def ajuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = AJUDA_TEXTO
    await update.message.reply_text(texto, parse_mode="Markdown", reply_markup=botao_voltar())


async def produtos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = PRODUTOS_TEXTO
    await update.message.reply_text(texto, parse_mode="Markdown", reply_markup=botao_voltar())


async def catalogo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    linhas = ["🗂 *Catálogo completo*", ""]
    for i, item in enumerate(CATALOGO_ITENS, start=1):
        linhas.append(f"*{i}. {item['nome']}*")
        linhas.append(item["descricao"])
        linhas.append(f"Preço: {item['preco']}")
        linhas.append("")
    linhas.append("Para solicitar, use /teste ou /whatsapp.")
    await update.message.reply_text("
".join(linhas), parse_mode="Markdown", reply_markup=botao_voltar())


async def precos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = PRECOS_TEXTO
    await update.message.reply_text(texto, parse_mode="Markdown", reply_markup=botao_voltar())


async def teste(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📝 Vamos montar seu pedido.

Primeiro, me envie seu *nome*.",
        parse_mode="Markdown",
    )
    return NOME


async def receber_nome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["nome"] = (update.message.text or "").strip()
    await update.message.reply_text("Agora envie sua *cidade*.", parse_mode="Markdown")
    return CIDADE


async def receber_cidade(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["cidade"] = (update.message.text or "").strip()
    await update.message.reply_text(
        "Qual é o *serviço de interesse*?",
        parse_mode="Markdown",
    )
    return INTERESSE


async def receber_interesse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["interesse"] = (update.message.text or "").strip()
    await update.message.reply_text(
        "Por fim, envie os *detalhes do pedido*.",
        parse_mode="Markdown",
    )
    return DETALHES


async def receber_detalhes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data["detalhes"] = (update.message.text or "").strip()

    nome = context.user_data.get("nome", "")
    cidade = context.user_data.get("cidade", "")
    interesse = context.user_data.get("interesse", "")
    detalhes = context.user_data.get("detalhes", "")

    link_final = pedido_whatsapp_link(nome, cidade, interesse, detalhes)

    resumo = (
        "✅ *Pedido montado com sucesso*

"
        f"*Nome:* {nome}
"
        f"*Cidade:* {cidade}
"
        f"*Serviço:* {interesse}
"
        f"*Detalhes:* {detalhes}

"
        "Toque abaixo para enviar tudo pronto no WhatsApp."
    )

    teclado = InlineKeyboardMarkup([
        [InlineKeyboardButton("📞 Enviar no WhatsApp", url=link_final)],
        [InlineKeyboardButton("⬅️ Voltar ao menu", callback_data="menu")],
    ])

    await update.message.reply_text(resumo, parse_mode="Markdown", reply_markup=teclado)

    # 🔔 Notificação para admin
    for admin_id in ADMIN_IDS:
        try:
            await context.bot.send_message(
                chat_id=admin_id,
                text=(
                    "🚨 Novo pedido recebido!

"
                    f"Nome: {nome}
"
                    f"Cidade: {cidade}
"
                    f"Interesse: {interesse}
"
                    f"Detalhes: {detalhes}"
                ),
            )
        except Exception:
            pass

    context.user_data.clear()
    return ConversationHandler.END


async def cancelar_pedido(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "Pedido cancelado.",
        reply_markup=menu_principal(),
    )
    return ConversationHandler.END


async def whatsapp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"📞 Fale conosco no WhatsApp:\n{WHATSAPP_LINK}",
        reply_markup=botao_voltar(),
    )


async def suporte(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = SUPORTE_TEXTO
    await update.message.reply_text(texto, parse_mode="Markdown", reply_markup=botao_voltar())


async def admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id if update.effective_user else None
    if user_id not in ADMIN_IDS:
        await update.message.reply_text(
            "🔒 Painel admin bloqueado.

Para liberar, adicione seu ID no conjunto ADMIN_IDS no código.",
            reply_markup=botao_voltar(),
        )
        return

    total_itens = len(CATALOGO_ITENS)
    texto = (
        "📊 *Painel admin*

"
        f"• Marca: {NOME_MARCA}
"
        f"• Itens no catálogo: {total_itens}
"
        f"• Link do WhatsApp configurado: {'Sim' if '5500000000000' not in WHATSAPP_LINK else 'Não'}

"
        "Comandos úteis:
"
        "/catalogo - revisar catálogo
"
        "/precos - revisar preços
"
        "/teste - testar fluxo de pedido"
    )
    await update.message.reply_text(texto, parse_mode="Markdown", reply_markup=botao_voltar())


async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    respostas = {
        "menu": MSG_BOAS_VINDAS,
        "produtos": PRODUTOS_TEXTO,
        "catalogo": None,
        "precos": PRECOS_TEXTO,
        "suporte": SUPORTE_TEXTO,
        "ajuda": AJUDA_TEXTO,
        "cta_teste": "🔥 *Teste grátis ativado!*

Clique abaixo para falar direto no WhatsApp e receber seu acesso agora.",
        "cta_assinar": "💰 *Assinar por R$15/mês*

🔥 Promoção ativa hoje
⚡ Acesso imediato após pagamento

Clique abaixo e finalize agora.",,
    }

    if query.data == "menu":
        await query.edit_message_text(MSG_BOAS_VINDAS, reply_markup=menu_principal())
        return

    if query.data == "catalogo":
        linhas = ["🗂 *Catálogo completo*", ""]
        for i, item in enumerate(CATALOGO_ITENS, start=1):
            linhas.append(f"*{i}. {item['nome']}*")
            linhas.append(item["descricao"])
            linhas.append(f"Preço: {item['preco']}")
            linhas.append("")
        linhas.append("Para solicitar, use /teste ou o botão abaixo.")
        await query.edit_message_text("
".join(linhas), parse_mode="Markdown", reply_markup=botao_voltar())
        return

    if query.data in ("cta_teste", "cta_assinar"):
        texto = respostas.get(query.data)
        teclado = InlineKeyboardMarkup([
            [InlineKeyboardButton("📞 Ir para WhatsApp", url=WHATSAPP_LINK)],
            [InlineKeyboardButton("⬅️ Voltar ao menu", callback_data="menu")],
        ])
        await query.edit_message_text(texto, parse_mode="Markdown", reply_markup=teclado)
        return

    texto = respostas.get(query.data, "Opção não encontrada.")
    await query.edit_message_text(texto, parse_mode="Markdown", reply_markup=botao_voltar())


async def responder_texto(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = (update.message.text or "").strip().lower()

    # vendedor automático avançado
    if any(p in texto for p in ["teste", "grátis", "gratis"]):
        await update.message.reply_text(
            "🔥 Tenho um teste grátis liberado AGORA. Quer acesso imediato?",
            reply_markup=menu_principal(),
        )
        return

    if any(p in texto for p in ["preço", "preco", "valor", "quanto"]):
        await update.message.reply_text(
            "💰 Plano completo por apenas *R$15/mês*

🔥 Promoção de hoje
⚡ Liberação imediata

Quer assinar agora?",
            parse_mode="Markdown",
            reply_markup=menu_principal(),
        )
        return

    if any(p in texto for p in ["travando", "funciona", "qualidade"]):
        await update.message.reply_text(
            "🚀 Sem travamentos, qualidade top. Posso liberar um teste agora pra você ver na prática.",
            reply_markup=menu_principal(),
        )
        return

    if any(p in texto for p in ["confia", "seguro", "vale a pena"]):
        await update.message.reply_text(
            "✅ Mais de 100 clientes ativos usando diariamente. Pode testar sem compromisso.",
            reply_markup=menu_principal(),
        )
        return

    for palavra, resposta in PALAVRAS_CHAVE.items():
        if palavra in texto:
            await update.message.reply_text(resposta, reply_markup=menu_principal())
            return

    await update.message.reply_text(
        "👇 Escolha uma opção abaixo",
        reply_markup=menu_principal(),
    )


def main():
    if not TOKEN:
        raise ValueError("Defina a variável de ambiente TOKEN antes de rodar o bot.")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("ajuda", ajuda))
    app.add_handler(CommandHandler("produtos", produtos))
    app.add_handler(CommandHandler("catalogo", catalogo))
    app.add_handler(CommandHandler("precos", precos))
    pedido_handler = ConversationHandler(
        entry_points=[CommandHandler("teste", teste)],
        states={
            NOME: [MessageHandler(filters.TEXT & ~filters.COMMAND, receber_nome)],
            CIDADE: [MessageHandler(filters.TEXT & ~filters.COMMAND, receber_cidade)],
            INTERESSE: [MessageHandler(filters.TEXT & ~filters.COMMAND, receber_interesse)],
            DETALHES: [MessageHandler(filters.TEXT & ~filters.COMMAND, receber_detalhes)],
        },
        fallbacks=[CommandHandler("cancelar", cancelar_pedido)],
    )

    app.add_handler(pedido_handler)
    app.add_handler(CommandHandler("whatsapp", whatsapp))
    app.add_handler(CommandHandler("suporte", suporte))
    app.add_handler(CommandHandler("admin", admin))
    app.add_handler(CallbackQueryHandler(callback_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder_texto))

    print("Bot rodando...")
    app.run_polling()


if __name__ == "__main__":
    main()
