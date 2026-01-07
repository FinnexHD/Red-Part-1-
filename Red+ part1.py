#========================
# Rules Command
#========================

@bot.command()
async def rules(ctx):
    from discord.ui import Button, View

    # Allgemeines Discord-Regelwerk in mehreren Sprachen
    rules_texts = {
        "de": {
            "title": "📋 Serverregeln",
            "description": "Bitte lies die Regeln sorgfältig und halte dich daran, um ein respektvolles Miteinander zu gewährleisten.",
            "rules": (
                "1️⃣ Kein Spam oder Werbung\n"
                "2️⃣ Kein Hass, Beleidigungen oder Diskriminierung\n"
                "3️⃣ Kein NSFW oder unangemessene Inhalte\n"
                "4️⃣ Kein Raiden, Phishing oder Betrug\n"
                "5️⃣ Respektiere die Staff-Entscheidungen\n"
                "6️⃣ Nutze die Kanäle gemäß ihrer Beschreibung\n"
                "7️⃣ Kein massives Taggen oder Pingen von Mitgliedern"
            ),
            "footer": "Red Bot • Bitte respektiere die Regeln"
        },
        "en": {
            "title": "📋 Server Rules",
            "description": "Please read the rules carefully and follow them to ensure a respectful community.",
            "rules": (
                "1️⃣ No spam or advertising\n"
                "2️⃣ No hate, insults, or discrimination\n"
                "3️⃣ No NSFW or inappropriate content\n"
                "4️⃣ No raiding, phishing, or scamming\n"
                "5️⃣ Respect staff decisions\n"
                "6️⃣ Use channels according to their description\n"
                "7️⃣ No excessive tagging or pinging of members"
            ),
            "footer": "Red Bot • Please respect the rules"
        },
        "es": {
            "title": "📋 Reglas del Servidor",
            "description": "Por favor, lee las reglas cuidadosamente y síguelas para mantener una comunidad respetuosa.",
            "rules": (
                "1️⃣ No spam ni publicidad\n"
                "2️⃣ No odio, insultos ni discriminación\n"
                "3️⃣ No contenido NSFW o inapropiado\n"
                "4️⃣ No ataques, phishing o estafas\n"
                "5️⃣ Respeta las decisiones del staff\n"
                "6️⃣ Usa los canales según su descripción\n"
                "7️⃣ No etiquetes o molestes excesivamente a otros miembros"
            ),
            "footer": "Red Bot • Por favor respeta las reglas"
        }
    }

    # Funktion zum Erstellen des Embeds
    def create_rules_embed(lang="en"):
        data = rules_texts[lang]
        embed = discord.Embed(
            title=data["title"],
            description=data["description"],
            color=discord.Color.dark_blue()
        )
        embed.add_field(name="📌 Regeln", value=data["rules"], inline=False)
        embed.set_footer(text=data["footer"])
        return embed

    # View mit Sprach-Buttons
    class RulesView(View):
        def __init__(self):
            super().__init__(timeout=None)
            self.add_item(Button(label="🇩🇪 Deutsch", style=discord.ButtonStyle.primary, custom_id="rules_de"))
            self.add_item(Button(label="🇬🇧 English", style=discord.ButtonStyle.primary, custom_id="rules_en"))
            self.add_item(Button(label="🇪🇸 Español", style=discord.ButtonStyle.primary, custom_id="rules_es"))

    view = RulesView()
    message = await ctx.send(embed=create_rules_embed("en"), view=view)

    # Callback-Funktion für Buttons (nur für klickende Person)
    async def handle_lang(interaction: discord.Interaction, lang: str):
        embed = create_rules_embed(lang)
        await interaction.response.send_message(embed=embed, ephemeral=True)

    # Buttons mit Callbacks verbinden
    for button in view.children:
        if isinstance(button, Button):
            if button.custom_id == "rules_de":
                button.callback = lambda inter, lang="de": handle_lang(inter, lang)
            elif button.custom_id == "rules_en":
                button.callback = lambda inter, lang="en": handle_lang(inter, lang)
            elif button.custom_id == "rules_es":
                button.callback = lambda inter, lang="es": handle_lang(inter, lang)
