from typing import List


class Supervisor:
    def __init__(self):
        pass

    def aggregate(self, results: List[dict], top_n_buy: int = 3) -> dict:
        buys = [r for r in results if r.get("recommendation") == "BUY"]
        sells = [r for r in results if r.get("recommendation") == "SELL"]
        holds = [r for r in results if r.get("recommendation") == "HOLD"]
        # rank buys by predicted return
        buys_sorted = sorted(buys, key=lambda x: x.get("predicted_next_return", 0), reverse=True)
        return {
            "top_buys": buys_sorted[:top_n_buy],
            "sells": sells,
            "holds": holds,
            "summary": {
                "total": len(results),
                "buys": len(buys),
                "sells": len(sells),
                "holds": len(holds),
            },
        }
