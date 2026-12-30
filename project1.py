"""Project 1"""

import matplotlib.pyplot as plt


def read_percentage(message, default):
    """Read a percentage between 0 and 100. Press Enter to use the default."""
    while True:
        value = input(f"{message} [{default}%]: ").strip()
        if not value:
            return default / 100

        try:
            number = float(value.replace(",", "."))
            if 0 <= number <= 100:
                return number / 100
        except ValueError:
            pass

        print("لطفاً عددی بین 0 تا 100 وارد کنید.")


def show_percent(title, value):
    if value is None:
        print(f"{title}: تعریف‌ نشده (احتمال شرط برابر صفر است).")
    else:
        print(f"{title}: {value:.4f}  ({value * 100:.2f}%)")


def draw_probability_tree(p_error, p_detect, p_false_alarm):
    """Draw the error/healthy -> alert/no-alert probability tree."""
    p_healthy = 1 - p_error
    p_miss = 1 - p_detect
    p_no_false_alarm = 1 - p_false_alarm

    points = {
        "start": (0, 0.50),
        "error": (1.1, 0.77),
        "healthy": (1.1, 0.23),
        "error_alert": (2.4, 0.91),
        "error_no_alert": (2.4, 0.65),
        "healthy_alert": (2.4, 0.35),
        "healthy_no_alert": (2.4, 0.09),
    }

    branches = [
        ("start", "error", f"P(Error) = {p_error:.1%}", 0.04),
        ("start", "healthy", f"P(Healthy) = {p_healthy:.1%}", -0.04),
        ("error", "error_alert", f"P(Alert | Error) = {p_detect:.1%}", 0.025),
        ("error", "error_no_alert", f"P(No alert | Error) = {p_miss:.1%}", 0.025),
        ("healthy", "healthy_alert", f"P(Alert | Healthy) = {p_false_alarm:.1%}", -0.025),
        ("healthy", "healthy_no_alert", f"P(No alert | Healthy) = {p_no_false_alarm:.1%}", -0.025),
    ]

    fig, ax = plt.subplots(figsize=(12, 6))
    for first, second, label, offset in branches:
        x1, y1 = points[first]
        x2, y2 = points[second]
        ax.plot([x1, x2], [y1, y2], color="steelblue", linewidth=1.8)
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + offset, label,
                ha="center", va="center", fontsize=8)

    
    for name, label in (("start", "Server"), ("error", "Faulty"),
                        ("healthy", "Healthy")):
        x, y = points[name]
        ax.scatter(x, y, s=650, color="lightsteelblue", edgecolor="navy", zorder=3)
        ax.text(x, y, label, ha="center", va="center", fontsize=9, zorder=4)

    terminal_labels = {
        "error_alert": f"Error + alert\nJoint probability: {p_error * p_detect:.2%}",
        "error_no_alert": f"Error + no alert\nJoint probability: {p_error * p_miss:.2%}",
        "healthy_alert": f"Healthy + false alert\nJoint probability: {p_healthy * p_false_alarm:.2%}",
        "healthy_no_alert": f"Healthy + no alert\nJoint probability: {p_healthy * p_no_false_alarm:.2%}",
    }
    for name, label in terminal_labels.items():
        x, y = points[name]
        ax.scatter(x, y, s=45, color="darkorange", zorder=3)
        ax.text(x + 0.12, y, label, ha="left", va="center", fontsize=8)

    ax.set_title("Probability tree for server fault detection")
    ax.set_xlim(-0.25, 4.0)
    ax.set_ylim(0, 1)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig("project1_probability_tree.png", dpi=160)


def main():
    print("\nپروژه اول: احتمال شرطی و قضیه بیز در تشخیص خطای سرور")
    print("درصدها را وارد کنید؛ برای استفاده از مقدار پیش‌ فرض Enter بزنید.\n")

    p_error = read_percentage("احتمال اولیه معیوب بودن سرور", 5)
    p_detect = read_percentage("احتمال هشدار در صورت معیوب بودن سرور", 90)
    p_false_alarm = read_percentage("احتمال هشدار اشتباه برای سرور سالم", 10)

    p_healthy = 1 - p_error
    p_alert = p_error * p_detect + p_healthy * p_false_alarm
    p_no_alert = 1 - p_alert

    p_error_given_alert = (
        p_error * p_detect / p_alert if p_alert > 0 else None
    )
    p_healthy_given_alert = (
        p_healthy * p_false_alarm / p_alert if p_alert > 0 else None
    )
    p_error_given_no_alert = (
        p_error * (1 - p_detect) / p_no_alert if p_no_alert > 0 else None
    )
    p_healthy_given_no_alert = (
        p_healthy * (1 - p_false_alarm) / p_no_alert
        if p_no_alert > 0 else None
    )

    print("\n--- بخش اول: احتمال‌های معمولی ---")
    show_percent("احتمال معیوب بودن سرور", p_error)
    show_percent("احتمال سالم بودن سرور", p_healthy)
    show_percent("احتمال صدور هشدار", p_alert)
    show_percent("احتمال عدم صدور هشدار", p_no_alert)

    print("\n--- بخش دوم و سوم: احتمال‌های شرطی و قضیه بیز ---")
    show_percent("احتمال معیوب بودن سرور به شرط صدور هشدار", p_error_given_alert)
    show_percent("احتمال سالم بودن سرور به شرط صدور هشدار", p_healthy_given_alert)
    show_percent("احتمال معیوب بودن سرور به شرط عدم صدور هشدار", p_error_given_no_alert)
    show_percent("احتمال سالم بودن سرور به شرط عدم صدور هشدار", p_healthy_given_no_alert)

    print("\n--- نکته بیز ---")
    print("دقت تشخیص، احتمال هشدار در صورت وجود خطاست؛ اما احتمال خطا پس از هشدار")
    print("به احتمال اولیه خطا و هشدارهای اشتباه نیز وابسته است.")

    #نمودار1
    fig, ax = plt.subplots(figsize=(7, 5))
    values = [p_error, p_error_given_alert]
    labels = ["Before alert", "Given alert"]
    bars = ax.bar(labels, [v if v is not None else 0 for v in values],
                  color=["cornflowerblue", "darkorange"])
    ax.set_ylim(0, 1)
    ax.set_ylabel("Probability")
    ax.set_title("Prior and posterior probability of server error")
    for bar, value in zip(bars, values):
        label = "Undefined" if value is None else f"{value:.2%}"
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.02,
                label, ha="center")
    fig.tight_layout()
    fig.savefig("project1_prior_vs_posterior.png", dpi=160)

    # نمودار 2
    scenarios = [("Ordinary", p_error, p_healthy)]
    if p_alert > 0:
        scenarios.append(("Given alert", p_error_given_alert, p_healthy_given_alert))
    if p_no_alert > 0:
        scenarios.append(("Given no alert", p_error_given_no_alert, p_healthy_given_no_alert))

    labels = [item[0] for item in scenarios]
    error_values = [item[1] for item in scenarios]
    healthy_values = [item[2] for item in scenarios]
    positions = list(range(len(labels)))
    width = 0.36

    fig, ax = plt.subplots(figsize=(8, 5))
    error_bars = ax.bar([p - width / 2 for p in positions], error_values,
                        width, label="Error", color="tomato")
    healthy_bars = ax.bar([p + width / 2 for p in positions], healthy_values,
                          width, label="Healthy", color="seagreen")
    ax.set_xticks(positions, labels)
    ax.set_ylim(0, 1)
    ax.set_ylabel("Probability")
    ax.set_title("Error and healthy probabilities")
    ax.legend()
    ax.bar_label(error_bars, fmt="%.2f", padding=2, fontsize=8)
    ax.bar_label(healthy_bars, fmt="%.2f", padding=2, fontsize=8)
    fig.tight_layout()
    fig.savefig("project1_conditional_comparison.png", dpi=160)

    draw_probability_tree(p_error, p_detect, p_false_alarm)
    print("\nنمودارها ذخیره شدند:")
    print("- project1_prior_vs_posterior.png")
    print("- project1_conditional_comparison.png")
    print("- project1_probability_tree.png")
    plt.show()


if __name__ == "__main__":
    main()
