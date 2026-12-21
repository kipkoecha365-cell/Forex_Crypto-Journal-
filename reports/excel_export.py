

from pathlib import Path

from openpyxl import Workbook

from openpyxl.styles import Font, PatternFill

from modules.trades import get_trades


def export_trades_to_excel(output_path=None):

    if output_path is None:
        output_path = Path("reports") / "trade_history.xlsx"

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    trades = get_trades()

    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "Trade History"

    headers = [
        "Trade ID",
        "Account",
        "Symbol",
        "Market",
        "Direction",
        "Status",
        "Entry price",
        "Exit price",
        "Quantity",
        "Gross P&L",
        "Fees",
        "Net P&L",
        "Entry Time",
        "Exit Time",

    ]


    sheet.append(headers)

    for cell in sheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            start_color="1F4E78",
            end_color="1F4E78",
            fill_type="solid"
        )

    for trade in trades:
        sheet.append([
            trade["trade_id"],
            trade["account_name"],

            trade["symbol"],
            trade["market_type"],
            trade["direction"],
            trade["status"],

            trade["entry_price"],
            trade["exit_price"],
            trade["quantity"],
            trade["gross_pnl"],
            trade["fees"],

            trade["net_pnl"],
            str(trade["entry_time"]),
            str(trade["exit_time"])
        ])

    sheet.freeze_panes = "A2"
    sheet.auto_filter.ref = sheet.dimensions

    workbook.save(output_path)

    return output_path