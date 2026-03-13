"""Shared constants for finance dashboard generation."""

CURRENCY_SYMBOLS = {
    "USD": "$", "EUR": "€", "GBP": "£", "JPY": "¥", "CNY": "¥",
    "KRW": "₩", "VND": "₫", "THB": "฿", "INR": "₹", "RUB": "₽",
    "BRL": "R$", "AUD": "A$", "CAD": "C$", "CHF": "CHF ", "SGD": "S$",
    "HKD": "HK$", "NZD": "NZ$", "MXN": "MX$", "PHP": "₱", "TWD": "NT$",
}

CATEGORY_COLORS = {
    "Food & Dining": "#FF6B6B",
    "Transport": "#4ECDC4",
    "Rent/Housing": "#45B7D1",
    "Utilities": "#96CEB4",
    "Entertainment": "#FFEAA7",
    "Health": "#DDA0DD",
    "Shopping": "#98D8C8",
    "Subscriptions": "#F7DC6F",
    "Education": "#BB8FCE",
    "Savings": "#52BE80",
    "Miscellaneous": "#AEB6BF",
}

PLOTLY_TEMPLATE = "plotly_white"
FONT_FAMILY = "Inter, Arial, sans-serif"


def get_currency_symbol(code):
    """Convert ISO currency code to display symbol."""
    return CURRENCY_SYMBOLS.get(code, code)


def get_color(category):
    """Get consistent color for a category."""
    return CATEGORY_COLORS.get(category, "#AEB6BF")
