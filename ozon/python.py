"""
Таблица с колонками: user_id, order_id, order_date, plan_order_date.

Гарантия: у каждого пользователя есть хотя бы один заказ (первый заказ) — это самая ранняя дата order_date.

Непрерывным считается заказ, если order_date == plan_order_date.

Нужно посчитать отношение количества пользователей, у которых первый заказ непрерывен, к количеству всех пользователей.
"""



df["order_date"] = pd.to_datetime(df["order_date"])
df["plan_order_date"] = pd.to_datetime(df["plan_order_date"])

# 1️⃣ Найти первый заказ каждого пользователя
first_orders = df.sort_values("order_date").groupby("user_id").first().reset_index()

# 2️⃣ Проверить условие непрерывности: order_date == plan_order_date
first_orders["is_continuous"] = first_orders["order_date"] == first_orders["plan_order_date"]

# 3️⃣ Посчитать отношение непрерывных первых заказов ко всем первым заказам
ratio = first_orders["is_continuous"].mean()  # mean работает как отношение True/Всего

print("Отношение непрерывных первых заказов:", ratio)




"""
or can be false"""

df["order_date"] = pd.to_datetime(df["order_date"])
df["plan_order_date"] = pd.to_datetime(df["plan_order_date"])
df = df.sort_values("order_date").groupby("user_id").first().reset_index()
# 1️⃣ Найти первый заказ каждого пользователя
for i in df.index:
    if df["order_date"][i] == df["plan_order_date"][i]:
        df["status"][i] = "True"
    else:
        df["status"][i] = "False"

status_ok = 0
status_false = 0
for name, group in df.groupsby("user_id"):
    if group.reset_index()["status"][0] == "True":
        status_ok += 1
        status_false += 1
    else:
        status_false += 1

print(round(status_ok / status_false, 2))

print("Отношение непрерывных первых заказов:", ratio)


