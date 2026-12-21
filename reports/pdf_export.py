from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape, A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle

)

from reportlab.lib.styles import getSampleStyleSheet

from modules.trades import get_trades

def export_trades_to_pdf(output_path=None):
    if output_path is None:
        output_path = Path("reports") / "trade_history.pdf"

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    trades = get_trades()

    document = SimpleDocTemplate(
        str(output_path),
        pagesize=landscape(A4)
    )

    styles = getSampleStyleSheet()

    content = [
        Paragraph("Forex & Crypto Trade Journal", styles["Title"]),
        Spacer(1,15),
        Paragraph("Trade History Report", styles["Heading2"]),
        Spacer(1,10)
    ]

    data = [[
        "ID",
        "Symbol",
        "Direction",
        "Status",
        "Entry",
        "Exit",
        "Quantity",
        "Net P&L"
    ]]

    for trade in trades:
        data.append([
            str(trade["trade_id"]),
            trade["symbol"],
            trade["direction"],
            trade["status"],
            str(trade["entry_price"]),
            str(trade["exit_price"]),
            str(trade["quantity"]),
            str(trade["net_pnl"])
        ])

        table = Table(data,repeatRows=1)

        table.setStyle(
            TableStyle([
                ("BACKGROUND", (0,0), (-1, 0), colors.darkblue),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0,0), (-1, -1), 0.5, colors.grey),
                ("PADDING", (0, 0), (-1, -1), 6),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE")

            ])
        )

        content.append(table)

        document.build(content)

        return output_path