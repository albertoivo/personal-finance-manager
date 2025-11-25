# balance_observer.py

class IBalanceObserver:
    def update(self, balance, transaction):
        """Handle balance updates."""
        raise NotImplementedError("Subclasses must implement update method.")


class PrintObserver(IBalanceObserver):
    def update(self, balance, transaction):
        """Print balance update message."""
        print(f"Balance updated: {balance} after transaction of {transaction.amount}")


class LowBalanceAlertObserver(IBalanceObserver):
    def __init__(self, threshold):
        self.threshold = threshold
        self.alert_triggered = False

    def update(self, balance, transaction):
        """Alert if balance drops below threshold."""
        if balance < self.threshold:
            if not self.alert_triggered:
                print(f"ALERT: Low balance! Current balance ${balance} is below threshold ${self.threshold}")
            self.alert_triggered = True
        else:
            if self.alert_triggered:
                print(f"Balance recovered: ${balance} is now above threshold ${self.threshold}")
            self.alert_triggered = False
