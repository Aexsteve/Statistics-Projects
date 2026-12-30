"""Project 2"""

import math
import numpy as np
import matplotlib.pyplot as plt


def read_positive_float(message, default, allow_zero=False):
    """Read a positive number (or non-negative number when allow_zero=True)."""
    while True:
        value = input(f"{message} [{default}]: ").strip()
        if not value:
            return float(default)

        try:
            number = float(value.replace(",", "."))
            if number >= 0 if allow_zero else number > 0:
                return number
        except ValueError:
            pass

        if allow_zero:
            print("لطفاً عددی بزرگ‌تر یا مساوی صفر وارد کنید.")
        else:
            print("لطفاً عددی بزرگ‌تر از صفر وارد کنید.")


def normal_pdf(x, mean, std):
    return (1 / (std * math.sqrt(2 * math.pi))) * np.exp(
        -0.5 * ((x - mean) / std) ** 2
    )


def normal_cdf(x, mean, std):
    """Normal cumulative distribution, calculated with Python's math.erf."""
    z = (x - mean) / (std * math.sqrt(2))
    return 0.5 * (1 + math.erf(z))


def exponential_survival(t, rate):
    """P(T > t) for an exponential random variable."""
    return math.exp(-rate * t)


def print_result(label, value):
    print(f"{label:<64} {value:.4f}  ({value * 100:.2f}%)")


def draw_normal_charts(mean, std, threshold, normal_tail):
    
    x_min = min(mean - 4 * std, threshold - std)
    x_max = max(mean + 4 * std, threshold + 4 * std)
    x = np.linspace(x_min, x_max, 800)
    y = normal_pdf(x, mean, std)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, y, label="Normal density")
    selected = x >= threshold
    ax.fill_between(x[selected], y[selected], alpha=0.35,
                    label=f"P(X > {threshold:g}) = {normal_tail:.4f}")
    ax.axvline(threshold, linestyle="--", color="black",
               label=f"Threshold = {threshold:g}")
    ax.set_title("Normal distribution: ordinary probability")
    ax.set_xlabel("Response time (ms)")
    ax.set_ylabel("Density")
    ax.legend()
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig("project2_normal_original.png", dpi=160)

    
    x_cond = np.linspace(threshold, x_max, 700)
    y_cond = normal_pdf(x_cond, mean, std) / normal_tail

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x_cond, y_cond, color="darkorange", label="Conditional density")
    ax.fill_between(x_cond, y_cond, alpha=0.35)
    ax.set_title(f"Conditional normal density: X given X > {threshold:g}")
    ax.set_xlabel("Response time (ms)")
    ax.set_ylabel("Conditional density")
    ax.legend()
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig("project2_normal_conditional.png", dpi=160)


def draw_exponential_charts(rate, threshold, tail_probability):

    x_max = max(threshold + 13 / rate, 10 / rate)
    x = np.linspace(0, x_max, 800)
    y = rate * np.exp(-rate * x)

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(x, y, label="Exponential density")
    selected = x >= threshold
    ax.fill_between(x[selected], y[selected], alpha=0.35,
                    label=f"P(T > {threshold:g}) = {tail_probability:.4f}")
    ax.axvline(threshold, linestyle="--", color="black",
               label=f"Threshold = {threshold:g}")
    ax.set_title("Exponential distribution: ordinary probability")
    ax.set_xlabel("Operating time")
    ax.set_ylabel("Density")
    ax.legend()
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig("project2_exponential_original.png", dpi=160)

    t_cond = np.linspace(threshold, x_max, 700)
    y_cond = rate * np.exp(-rate * (t_cond - threshold))

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(t_cond, y_cond, color="darkorange", label="Conditional density")
    ax.fill_between(t_cond, y_cond, alpha=0.35)
    ax.set_title(f"Conditional exponential density: T given T > {threshold:g}")
    ax.set_xlabel("Operating time")
    ax.set_ylabel("Conditional density")
    ax.legend()
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig("project2_exponential_conditional.png", dpi=160)


def main():
    print("\nپروژه دوم: توزیع نرمال و نمایی در سیستم‌های کامپیوتری")
    print("برای استفاده از مقادیر پیش‌ فرض، در هر ورودی Enter بزنید.\n")

    # تنظیمات توزیع نرمال
    mean = read_positive_float("میانگین زمان پاسخ‌گویی (میلی‌ ثانیه)", 100, allow_zero=True)
    std = read_positive_float("انحراف معیار زمان پاسخ‌گویی", 15)
    normal_threshold = read_positive_float("آستانه زمان پاسخ‌گویی (میلی‌ ثانیه)", 120,
                                           allow_zero=True)
    normal_extra = 10  

    # احتمالات برای x
    p_less_than_100 = normal_cdf(100, mean, std)
    p_normal_tail = 1 - normal_cdf(normal_threshold, mean, std)
    p_between_85_115 = normal_cdf(115, mean, std) - normal_cdf(85, mean, std)
    p_above_threshold_plus_10 = 1 - normal_cdf(
        normal_threshold + normal_extra, mean, std
    )
    p_normal_conditional = (
        p_above_threshold_plus_10 / p_normal_tail
        if p_normal_tail > 0 else float("nan")
    )

    print("\n--- بخش الف: توزیع نرمال ---")
    print_result("P(X < 100)", p_less_than_100)
    print_result(f"P(X > {normal_threshold:g})", p_normal_tail)
    print_result("P(85 < X < 115)", p_between_85_115)
    print_result(f"P(X > {normal_threshold + normal_extra:g})",
                 p_above_threshold_plus_10)
    print_result(
        f"P(X > {normal_threshold + normal_extra:g} | X > {normal_threshold:g})",
        p_normal_conditional
    )

    if p_normal_tail > 0:
        draw_normal_charts(mean, std, normal_threshold, p_normal_tail)
    else:
        print("با این ورودی‌ها احتمال شرط صفر است؛ نمودار شرطی نرمال رسم نمی‌شود.")

    # توزیع نمایی
    rate = read_positive_float("پارامتر لامبدا در توزیع نمایی", 0.2)
    exp_threshold = read_positive_float("شرط زمان کارکرد سرور", 5,
                                         allow_zero=True)
    first_period = 2
    interval_length = 5
    extra_lifetime = 3

    # احتمال
    p_fail_first_2 = 1 - exponential_survival(first_period, rate)
    p_survive_threshold = exponential_survival(exp_threshold, rate)
    p_fail_in_interval = (
        exponential_survival(exp_threshold, rate)
        - exponential_survival(exp_threshold + interval_length, rate)
    )
    p_survive_extra = exponential_survival(extra_lifetime, rate)
    p_exp_conditional = (
        exponential_survival(exp_threshold + extra_lifetime, rate)
        / p_survive_threshold
        if p_survive_threshold > 0 else float("nan")
    )

    print("\n--- بخش ب: توزیع نمایی ---")
    print_result("P(T < 2)", p_fail_first_2)
    print_result(f"P(T > {exp_threshold:g})", p_survive_threshold)
    print_result(
        f"P({exp_threshold:g} < T < {exp_threshold + interval_length:g})",
        p_fail_in_interval
    )
    print_result(
        f"P(T > {exp_threshold + extra_lifetime:g} | T > {exp_threshold:g})",
        p_exp_conditional
    )
    print_result("P(T > 3) (برای مقایسه با خاصیت بی‌حافظگی)", p_survive_extra)

    draw_exponential_charts(rate, exp_threshold, p_survive_threshold)

    print("\n--- جدول خلاصه نتایج ---")
    print("توزیع       | احتمال                         | مقدار")
    print("------------|--------------------------------|--------")
    print(f"نرمال       | P(X < 100)                     | {p_less_than_100:.4f}")
    print(f"نرمال       | P(X > threshold)               | {p_normal_tail:.4f}")
    print(f"نرمال       | P(X > threshold + 10)           | {p_above_threshold_plus_10:.4f}")
    print(f"نرمال       | P(85 < X < 115)                | {p_between_85_115:.4f}")
    print(f"نرمال       | احتمال شرطی                    | {p_normal_conditional:.4f}")
    print(f"نمایی       | P(T < 2)                       | {p_fail_first_2:.4f}")
    print(f"نمایی       | P(T > threshold)               | {p_survive_threshold:.4f}")
    print(f"نمایی       | احتمال خرابی در بازه بعدی      | {p_fail_in_interval:.4f}")
    print(f"نمایی       | احتمال شرطی                    | {p_exp_conditional:.4f}")

    print("\n--- پاسخ پرسش‌های تحلیلی ---")
    print("1) در احتمال شرطی، بخش خارج از شرط حذف می‌شود و چگالی بخش مجاز")
    print("   بر احتمال همان بخش تقسیم می‌شود؛ بنابراین مساحت کل برابر یک می‌شود.")
    print("2) توزیع نرمالِ شرطی، نرمال کامل نیست؛ بلکه یک توزیع نرمال بریده‌شده است.")
    print("3) توزیع نمایی خاصیت بی‌حافظگی دارد: زمان باقی‌مانده، مستقل از زمان سپری‌شده است.")
    print("4) توزیع نرمال خاصیت بی‌حافظگی ندارد؛ این ویژگی مخصوص توزیع نمایی است.")

    print("\nنمودارها در کنار فایل برنامه ذخیره شدند:")
    print("- project2_normal_original.png")
    print("- project2_normal_conditional.png")
    print("- project2_exponential_original.png")
    print("- project2_exponential_conditional.png")
    plt.show()


if __name__ == "__main__":
    main()
