try:
    import matplotlib
    matplotlib.use('Agg') # Non-interactive backend
    import matplotlib.pyplot as plt
    import io
    MATPLOTLIB_AVAILABLE = True
except ImportError:
    MATPLOTLIB_AVAILABLE = False

class Plotter:
    def __init__(self, config):
        self.config = config
        self._warned = False

    def is_available(self):
        if not self.config.enabled:
            return False
        if not MATPLOTLIB_AVAILABLE and not self._warned:
            print("WARNING: matplotlib not found. Plotting disabled.")
            self._warned = True
        return MATPLOTLIB_AVAILABLE

    def generate_chart(self, history):
        """Generate a line chart from history and return as BytesIO."""
        if not self.is_available() or not history:
            return None

        try:
            plt.figure(figsize=(10, 5))
            steps = [h["step"] for h in history]
            
            for metric in self.config.metrics:
                values = [h.get(metric) for h in history if metric in h]
                if values:
                    # Sync steps with values if some are missing
                    metric_steps = [h["step"] for h in history if metric in h]
                    plt.plot(metric_steps, values, label=metric)

            plt.title("Training Metrics")
            plt.xlabel("Steps")
            plt.ylabel("Value")
            plt.legend()
            plt.grid(True)

            buf = io.BytesIO()
            plt.savefig(buf, format='png')
            plt.close()
            buf.seek(0)
            return buf
        except Exception as e:
            print(f"Error generating chart: {e}")
            return None