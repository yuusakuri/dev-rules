"""Unicode characters for the character codes of symbol fonts."""


from itertools import groupby


def table(first_code, characters):
    """Returns {code: character}. "." marks a code that the fonts of the image cannot show."""
    return {code: character for code, character in enumerate(characters.split(), first_code) if character != "."}


WINGDINGS = {
    0x20: " ",
    **table(0x21, "🖉 ✂ ✁ 👓 🕭 🕮 🕯 🕿 ✆ 🖂 🖃 📪 📫 📬 📭"),
    **table(0x30, ". . . 🗏 🗐 🗄 ⌛ 🖮 🖰 🖲 🖳 🖴 🖫 🖬 ✇ ✍"),
    **table(0x40, "🖎 ✌ 👌 👍 👎 ☜ ☞ ☝ ☟ 🖐 ☺ 😐 ☹ 💣 ☠ 🏳"),
    **table(0x50, "🏱 ✈ ☼ . ❄ . ✞ . ✠ ✡ ☪ ☯ . ☸ ♈ ♉"),
    **table(0x60, "♊ ♋ ♌ ♍ ♎ ♏ ♐ ♑ ♒ ♓ 🙰 🙵 ● 🔾 ■ □"),
    **table(0x70, "🞐 ❑ ❒ ⬧ ⧫ ◆ ❖ ⬥ ⌧ ⮹ ⌘ 🏵 🏶 🙶 🙷"),
    **table(0x80, "⓪ ① ② ③ ④ ⑤ ⑥ ⑦ ⑧ ⑨ ⑩ ⓿ ❶ ❷ ❸ ❹"),
    **table(0x90, "❺ ❻ ❼ ❽ ❾ ❿ 🙢 🙠 🙡 🙣 🙞 🙜 🙝 🙟 · •"),
    **table(0xA0, "▪ ⚪ 🞆 🞈 ◉ ◎ 🔿 ▪ ◻ 🟂 ✦ ★ ✶ ✴ ✹ ✵"),
    **table(0xB0, "⯐ ⌖ ✧ ⌑ ⯑ ✪ ✰ 🕐 🕑 🕒 🕓 🕔 🕕 🕖 🕗 🕘"),
    **table(0xC0, "🕙 🕚 🕛 ⮰ ⮱ ⮲ ⮳ ⮴ ⮵ ⮶ ⮷ 🙪 🙫 🙕 🙔 🙗"),
    **table(0xD0, "🙖 🙐 🙑 🙒 🙓 ⌫ ⌦ ⮘ ⮚ ⮙ ⮛ ⮈ ⮊ ⮉ ⮋ 🡨"),
    **table(0xE0, "🡪 🡩 🡫 🡬 🡭 🡯 🡮 🡸 🡺 🡹 🡻 🡼 🡽 🡿 🡾 ⇦"),
    **table(0xF0, "⇨ ⇧ ⇩ ⬄ ⇳ ⬁ ⬀ ⬃ ⬂ 🢬 🢭 🗶 ✓ 🗷 🗹"),
}
SYMBOL = {
    0x20: " ",
    **table(0x21, "! ∀ # ∃ % & ∍ ( ) ∗ + , −"),
    0x2E: ".",
    0x2F: "/",
    **table(0x30, "0 1 2 3 4 5 6 7 8 9 : ; < = > ?"),
    **table(0x40, "≅ Α Β Χ Δ Ε Φ Γ Η Ι ϑ Κ Λ Μ Ν Ο"),
    **table(0x50, "Π Θ Ρ Σ Τ Υ ς Ω Ξ Ψ Ζ [ ∴ ] ⊥ _"),
    **table(0x61, "α β χ δ ε φ γ η ι ϕ κ λ μ ν ο"),
    **table(0x70, "π θ ρ σ τ υ ϖ ω ξ ψ ζ { | } ∼"),
    **table(0xA0, "€ ϒ ′ ≤ ⁄ ∞ ƒ ♣ ♦ ♥ ♠ ↔ ← ↑ → ↓"),
    **table(0xB0, "° ± ″ ≥ × ∝ ∂ • ÷ ≠ ≡ ≈ …"),
    **table(0xBF, "↵ ℵ ℑ ℜ ℘ ⊗ ⊕ ∅ ∩ ∪ ⊃ ⊇ ⊄ ⊂ ⊆ ∈ ∉"),
    **table(0xD0, "∠ ∇ ® © ™ ∏ √ ⋅ ¬ ∧ ∨ ⇔ ⇐ ⇑ ⇒ ⇓"),
    **table(0xE0, "⋄ ⟨ ® © ™ ∑"),
    **table(0xF1, "⟩ ∫"),
}
FONTS = {"wingdings": WINGDINGS, "symbol": SYMBOL}
# LibreOffice can leave a blank for a symbol that the body font lacks, so each one needs a font that has it.
BODY_CHARACTERS = set(" ·⓪①②③④⑤⑥⑦⑧⑨⑩⓿❶❷❸❹❺❻❼❽❾❿")
DEJAVU_CHARACTERS = set("☺😐☹✞✠✡☪☯☸♈♉♊♋♌♍♎♏♐♑♒♓⌑")


def display_font(character, table):
    """Returns the font that shows a character, or None for the body font."""
    if table is not WINGDINGS or character in BODY_CHARACTERS:
        return None
    return "DejaVu Sans" if character in DEJAVU_CHARACTERS else "Noto Sans Symbols2"


def to_unicode(text, font):
    """Converts text in a symbol font to [(display font | None, Unicode text)].

    Returns None if a character cannot be converted.
    """
    characters = FONTS.get(font.lower(), {})
    output = []
    for character in text:
        code = ord(character)
        if 0xF020 <= code <= 0xF0FF:
            code -= 0xF000
        if code > 0xFF:
            # Word does not use the symbol font for other characters, such as Japanese text.
            output.append((None, character))
        elif code in characters:
            output.append((display_font(characters[code], characters), characters[code]))
        else:
            return None
    return [(name, "".join(item[1] for item in items)) for name, items in groupby(output, lambda item: item[0])]
