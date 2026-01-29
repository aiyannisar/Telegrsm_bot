from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# ================= CONFIG =================
BOT_TOKEN = "8242677427:AAFYO3UeCYgHMgMz-OF1M7qmyKOttfV92ws"
ADMIN_ID = 6923581021
QR_IMAGE = "images/qr.png"
# =========================================


# ---------- PRODUCTS ----------
PRODUCTS = {
    "youtube": ("▶️ YouTube + YT Music", 32, "images/youtube.png", "No Ads • Background Play"),
    "spotify": ("🎵 Spotify (2 Months)", 70, "images/spotify.png", "No Ads • Offline"),
    "prime": ("📦 Prime Video", 40, "images/prime.png", "Movies • Free Delivery"),
    "hotstar": ("🔥 JioHotstar", 40, "images/hotstar.png", "Live Sports"),
    "sony": ("📺 Sony Liv", 40, "images/sony.png", "Sports • Series"),
    "hoichoi": ("🎭 Hoichoi", 40, "images/hoichoi.png", "Bengali Originals"),
    "zee5": ("🔵 Zee5", 140, "images/zee5.png", "Premium Shows"),
    "canva": ("🎨 Canva Pro", 56, "images/canva.png", "Templates • Brand Kit"),
    "whatsapp": ("💬 WhatsApp Account", 110, "images/whatsapp.png", "Ready Account"),
    "telegram": ("👥 Telegram Account", 76, "images/telegram.png", "Instant Delivery"),
    "combo": ("🎟 Prime + YouTube Combo", 56, "images/combo.png", "Best Value"),
}

# ---------- GROWTH PACK ----------
GROWTH_PACK = {
    "name": "📈 Instagram Growth Pack",
    "price": 219,
    "image": "images/growth.png",
    "details": (
        "👁 Views – 10k\n"
        "🔁 Shares – 10k\n"
        "❤️ Likes – 1k\n"
        "👤 Followers – 1k\n\n"
        "⚡ Activation on username\n"
        "💎 Best value pack"
    )
}

GROWTH_SERVICES = {
    "view_10k": ("👁 10k Views", 9),
    "view_20k": ("👁 20k Views", 16),
    "view_50k": ("👁 50k Views", 25),
    "view_100k": ("👁 100k Views", 45),
    "like_1k": ("❤️ 1k Likes", 29),
    "like_2k": ("❤️ 2k Likes", 49),
    "follow_1k": ("👤 1k Followers", 179),
}


# ---------- START ----------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("▶️ YouTube", callback_data="youtube"),
         InlineKeyboardButton("🎵 Spotify", callback_data="spotify")],
        [InlineKeyboardButton("📦 Prime", callback_data="prime"),
         InlineKeyboardButton("🔥 Hotstar", callback_data="hotstar")],
        [InlineKeyboardButton("📺 Sony", callback_data="sony"),
         InlineKeyboardButton("🎭 Hoichoi", callback_data="hoichoi")],
        [InlineKeyboardButton("🔵 Zee5", callback_data="zee5"),
         InlineKeyboardButton("🎨 Canva", callback_data="canva")],
        [InlineKeyboardButton("💬 WhatsApp", callback_data="whatsapp"),
         InlineKeyboardButton("👥 Telegram", callback_data="telegram")],
        [InlineKeyboardButton("📈 Instagram Growth Pack", callback_data="growth")],
        [InlineKeyboardButton("🎟 Combo Offer", callback_data="combo")]
    ]

    await update.message.reply_photo(
        photo=open("images/banner.png", "rb"),
        caption="👋 *Welcome to 3xai Store*\n\nSelect a product 👇",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ---------- PRODUCT DETAILS ----------
async def product(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    # ----- GROWTH PACK -----
    if query.data == "growth":
        context.user_data["product"] = GROWTH_PACK["name"]
        context.user_data["price"] = GROWTH_PACK["price"]

        await context.bot.send_photo(
            chat_id=query.message.chat_id,
            photo=open(GROWTH_PACK["image"], "rb"),
            caption=(
                f"*{GROWTH_PACK['name']}*\n\n"
                f"💰 Price: *₹{GROWTH_PACK['price']}*\n\n"
                f"{GROWTH_PACK['details']}"
            ),
            parse_mode="Markdown",
            reply_markup=InlineKeyboardMarkup([
                [InlineKeyboardButton("🛒 Buy Full Pack", callback_data="growth_buy")],
                [InlineKeyboardButton("📊 Individual Services", callback_data="growth_services")],
                [InlineKeyboardButton("⬅️ Back", callback_data="back")]
            ])
        )
        return

    # ----- NORMAL PRODUCTS -----
    name, price, image, features = PRODUCTS[query.data]
    context.user_data["product"] = name
    context.user_data["price"] = price

    await context.bot.send_photo(
        chat_id=query.message.chat_id,
        photo=open(image, "rb"),
        caption=(
            f"*{name}*\n\n"
            f"💰 Price: *₹{price}*\n"
            f"✨ {features}\n\n"
            "⚡ Fast Delivery"
        ),
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("🛒 Buy Now", callback_data="buy_now")],
            [InlineKeyboardButton("⬅️ Back", callback_data="back")]
        ])
    )


# ---------- BUY NOW → QR ----------
async def buy_now(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    await context.bot.send_photo(
        chat_id=query.message.chat_id,
        photo=open(QR_IMAGE, "rb"),
        caption=(
            f"*{context.user_data['product']}*\n\n"
            f"💰 Amount: *₹{context.user_data['price']}*\n\n"
            "📸 Scan QR & Pay\n"
            "After payment click *Payment Done* 👇"
        ),
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("✅ Payment Done", callback_data="paid")]
        ])
    )


# ---------- GROWTH BUY ----------
async def growth_buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await buy_now(update, context)


# ---------- GROWTH SERVICES ----------
async def growth_services(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    keyboard = [
        [InlineKeyboardButton("👁 10k – ₹9", callback_data="view_10k"),
         InlineKeyboardButton("👁 20k – ₹16", callback_data="view_20k")],
        [InlineKeyboardButton("👁 50k – ₹25", callback_data="view_50k"),
         InlineKeyboardButton("👁 100k – ₹45", callback_data="view_100k")],
        [InlineKeyboardButton("❤️ 1k Likes – ₹29", callback_data="like_1k"),
         InlineKeyboardButton("❤️ 2k Likes – ₹49", callback_data="like_2k")],
        [InlineKeyboardButton("👤 1k Followers – ₹179", callback_data="follow_1k")],
        [InlineKeyboardButton("⬅️ Back", callback_data="growth")]
    ]

    await query.message.reply_text(
        "📊 *Instagram Growth Services*\nChoose a service 👇",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


# ---------- GROWTH SERVICE BUY ----------
async def growth_service_buy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    name, price = GROWTH_SERVICES[query.data]
    context.user_data["product"] = name
    context.user_data["price"] = price

    await buy_now(update, context)


# ---------- PAYMENT DONE ----------
async def paid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user = query.from_user
    await query.answer()

    await context.bot.send_message(
        chat_id=ADMIN_ID,
        text=(
            "💰 *NEW ORDER*\n\n"
            f"👤 @{user.username}\n"
            f"🆔 `{user.id}`\n"
            f"📦 {context.user_data['product']}\n"
            f"💵 ₹{context.user_data['price']}"
        ),
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup([
            [InlineKeyboardButton("✔️ Approve", callback_data=f"approve_{user.id}")]
        ])
    )

    await query.message.reply_text("⏳ Payment received. Waiting for admin approval.")


# ---------- APPROVE ----------
async def approve(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = int(query.data.split("_")[1])
    await context.bot.send_message(
        chat_id=user_id,
        text="🎉 *Order Confirmed!* Delivery within 48 hours.",
        parse_mode="Markdown"
    )


# ---------- BACK ----------
async def back(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await start(update.callback_query, context)


# ---------- MAIN ----------
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(product, pattern="^(youtube|spotify|prime|hotstar|sony|hoichoi|zee5|canva|whatsapp|telegram|combo|growth)$"))
    app.add_handler(CallbackQueryHandler(buy_now, pattern="buy_now"))
    app.add_handler(CallbackQueryHandler(growth_buy, pattern="growth_buy"))
    app.add_handler(CallbackQueryHandler(growth_services, pattern="growth_services"))
    app.add_handler(CallbackQueryHandler(
        growth_service_buy,
        pattern="^(view_10k|view_20k|view_50k|view_100k|like_1k|like_2k|follow_1k)$"
    ))
    app.add_handler(CallbackQueryHandler(paid, pattern="paid"))
    app.add_handler(CallbackQueryHandler(approve, pattern="approve_"))
    app.add_handler(CallbackQueryHandler(back, pattern="back"))

    print("🤖 3xai Store Bot Running (ALL FIXED)")
    app.run_polling()


if __name__ == "__main__":
    main()
