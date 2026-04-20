import numpy as np
import matplotlib.pyplot as plt
import time

def f(x):
    """f(x) = x * [x]"""

    return x * np.floor(x)

def F(x):
    """     = 0, x <= 1
       F(x) = x, 1 < x <= 2    
            = 3, x >= 2
    """

    return np.where(x <= 1, 0.0, np.where(x <= 2, x, 3.0))

def f_n(x, n):
    """Приближающая простая функция f_n(x) = max(g_1(x), g_2(x), ..., g_n(x))"""

    fx = f(x)
    result = np.zeros_like(fx)
    for k in range(1, n + 1):
        g_k = np.where(fx >= k, float(k), np.floor(k * fx) / k)
        result = np.maximum(result, g_k)
    return result

def calculate_lebesgue(n, N=100_000):
    """Вычисление интеграла Лебега"""

    x = np.linspace(0, 4, N)
    return np.trapezoid(f_n(x, n), x)

def calculate_stieltjes(n, N=100_000):
    """Вычисление интеграла Лебега-Стилтьеса"""

    # Cкачки в точках разрыва
    jumps_res = f_n(1.0, n) * 1.0 + f_n(2.0, n) * 1.0
    
    # Непрерывная часть на интервале (1, 2)
    x_cont = np.linspace(1, 2, N)
    continuous_res = np.trapezoid(f_n(x_cont, n), x_cont)
    res = jumps_res + continuous_res
    return res


def calculational_part():
    """Метод для вычислительной части лабораторной"""

    # Строим графики f_n(x) для различных n и сравнивает с f(x)
    n_values = [1, 5, 20, 50]
    x_plot = np.linspace(0, 4, 1000)

    for n in n_values:
        plt.figure(figsize=(8, 4))
        plt.plot(x_plot, f(x_plot), 'r', label='$f(x)$', linewidth=2)
        plt.step(x_plot, f_n(x_plot, n), label=f'$f_{{{n}}}(x)$', where='post')
        
        plt.title(f"Приближение $f(x)$ простыми функциями $f_n(x)$ при n = {n}")
        plt.legend()
        plt.grid(True)
        plt.show()


    print("Полученные аналитические значения: интеграл Лебега = 17, интеграл Лебега-Стилтьеса = 6.5\n")

    # Получаем результаты вычисления интегралов при различных n = [10, 100, 1000]
    print(f"{'n':>5} | {'интеграл Лебега':>18} | {'интеграл Лебега-Стилтьеса':>18} | {'Время (секунд)':>10}")
    
    n_vals = [10, 100, 1000]
    for n in n_vals:
        start_time = time.time()
        res_lebeg = calculate_lebesgue(n)
        res_lebeg_stielt = calculate_stieltjes(n)
        working_time = time.time() - start_time
        print(f"{n:>5} | {res_lebeg:>18.6f} | {res_lebeg_stielt:>25.6f} | {working_time:>10.4f}")
    

if __name__ == "__main__":
    calculational_part()