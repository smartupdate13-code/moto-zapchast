import flet as ft
import requests

URL = "https://gsncqxhsgodwxhdpczwn.supabase.co"
KEY = "sb_publishable_r4uxE6CWfr4rX_JkIzoHGA_ipj44Dq6"
HDR = {"apikey": KEY, "Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}

TXT = {
    "uz": ["Юкланмоқда...", "✅ Уланди", "Омбор бўш", "Қидириш...", "Омбор", "Кирим", "Сотув / Чиқим", "Харид", "Тарих",
           "Товар номи", "Нархи", "Миқдори", "Омборга қўшиш", "Товарни танланг", "Сабаби (Брак / Ишлатилди)", "Ҳисобдан чиқариш",
           "Харид номи", "Изоҳ / Сони", "Рўйхатга қўшиш", "⚠️ Сотиб олиш керак (<= 2):", "✅ Олинган (кутилмоқда):",
           "📝 Қўшимча харидлар:", "та", "⚠️ Номи ва миқдорни ёзинг!", "✅ Қўшилди!", "⚠️ Товар ва миқдорни танланг!",
           "⚠️ Кам қолди -> Харидга тушди!", "✅ Бажарилди!", "❌ Товар кам!", "✅ Олинди!", "Қайтарилди!", "Сотилди"],
    "ru": ["Загрузка...", "✅ Подключено", "Склад пуст", "Поиск...", "Склад", "Приход", "Продажа / Спис.", "Закуп", "История",
           "Название товара", "Цена", "Количество", "Добавить", "Выберите товар", "Причина (Брак / Расход)", "Списать товар",
           "Что купить", "Примечание", "В список", "⚠️ Нужно купить (<= 2):", "✅ Куплено (ожидает):",
           "📝 Доп. покупки:", "шт", "⚠️ Введите название и кол-во!", "✅ Добавлено!", "⚠️ Выберите товар и кол-во!",
           "⚠️ Мало -> в Закуп!", "✅ Выполнено!", "❌ Недостаточно!", "✅ Куплено!", "Возвращено!", "Продано"]
}

def main(page: ft.Page):
    st = {"l": "uz", "p": []}
    t = lambda i: TXT[st["l"]][i]
    page.title = "Мото Запчаст"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = ft.Colors.GREY_100
    page.window_width, page.window_height = 430, 780
    msg_txt = ft.Text(t(0), size=12, weight="bold", color=ft.Colors.BLUE_700)

    def msg(s, c=ft.Colors.GREEN_700):
        msg_txt.value, msg_txt.color = s, c
        page.update()

    p_col = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)
    h_col = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)
    b_col = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)

    s_in = ft.TextField(prefix_icon=ft.Icons.SEARCH, bgcolor="white", height=45, on_change=lambda _: draw_p())
    n_in = ft.TextField(bgcolor="white")
    pr_in = ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white")
    st_in = ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white")
    w_dr = ft.Dropdown(bgcolor="white")
    w_am = ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white")
    w_rs = ft.TextField(bgcolor="white")
    bn_in = ft.TextField(expand=True, bgcolor="white")
    bt_in = ft.TextField(width=110, bgcolor="white")

    def set_bgt(pid, val):
        requests.patch(f"{URL}/rest/v1/products?id=eq.{pid}", json={"is_bought": val}, headers=HDR)
        msg(t(29) if val else t(30))
        load()

    def del_b(bid):
        requests.delete(f"{URL}/rest/v1/shopping_list?id=eq.{bid}", headers=HDR)
        load()

    def draw_p():
        p_col.controls.clear()
        q = (s_in.value or "").strip().lower()
        items = [p for p in st["p"] if q in p["name"].lower()]
        if not items:
            p_col.controls.append(ft.Text(t(2), color="grey"))
        for p in items:
            low = float(p["stock"]) <= 2 and not p.get("is_bought")
            bg = ft.Colors.RED_50 if low else (ft.Colors.GREEN_50 if p.get("is_bought") else ft.Colors.BLUE_50)
            cl = ft.Colors.RED_700 if low else (ft.Colors.GREEN_700 if p.get("is_bought") else ft.Colors.BLUE_800)
            p_col.controls.append(ft.Container(padding=12, bgcolor="white", border_radius=12, content=ft.Row([
                ft.Column([ft.Text(p["name"], size=16, weight="bold"), ft.Text(f"{t(10)}: {float(p['price']):,.0f}", size=12, color="grey")], spacing=2),
                ft.Container(padding=8, bgcolor=bg, border_radius=8, content=ft.Text(f"{p['stock']} {t(22)}", weight="bold", color=cl))
            ], alignment="spaceBetween")))
        page.update()

    def load():
        try:
            r = requests.get(f"{URL}/rest/v1/products?select=*&order=id.desc", headers=HDR, timeout=10)
            if r.status_code != 200:
                return msg(f"Error {r.status_code}", "red")
            st["p"] = r.json()
            draw_p()
            w_dr.options = [ft.dropdown.Option(p["name"]) for p in st["p"]]
            b_col.controls.clear()

            need = [x for x in st["p"] if float(x["stock"]) <= 2 and not x.get("is_bought")]
            if need:
                b_col.controls.append(ft.Text(t(19), weight="bold", color=ft.Colors.RED_700))
                for p in need:
                    b_col.controls.append(ft.Container(padding=10, bgcolor=ft.Colors.RED_50, border_radius=10, content=ft.Row([
                        ft.Text(f"{p['name']} ({p['stock']} {t(22)})", color=ft.Colors.RED_900, weight="bold"),
                        ft.IconButton(ft.Icons.CHECK_CIRCLE, icon_color="green", on_click=lambda e, i=p["id"]: set_bgt(i, True))
                    ], alignment="spaceBetween")))

            done = [x for x in st["p"] if float(x["stock"]) <= 2 and x.get("is_bought")]
            if done:
                b_col.controls.append(ft.Text(t(20), weight="bold", color=ft.Colors.GREEN_700))
                for p in done:
                    b_col.controls.append(ft.Container(padding=10, bgcolor=ft.Colors.GREEN_50, border_radius=10, content=ft.Row([
                        ft.Text(f"{p['name']} ({p['stock']} {t(22)})", color=ft.Colors.GREEN_900, weight="bold"),
                        ft.IconButton(ft.Icons.UNDO, icon_color="grey", on_click=lambda e, i=p["id"]: set_bgt(i, False))
                    ], alignment="spaceBetween")))

            rb = requests.get(f"{URL}/rest/v1/shopping_list?select=*&order=id.desc", headers=HDR, timeout=10)
            if rb.status_code == 200 and rb.json():
                b_col.controls.append(ft.Text(t(21), weight="bold", color=ft.Colors.BLUE_800))
                for it in rb.json():
                    b_col.controls.append(ft.Container(padding=10, bgcolor="white", border_radius=10, content=ft.Row([
                        ft.Text(f"{it['name']} ({it['note'] or ''})"),
                        ft.IconButton(ft.Icons.DELETE_OUTLINE, icon_color="red", on_click=lambda e, i=it["id"]: del_b(i))
                    ], alignment="spaceBetween")))

            rh = requests.get(f"{URL}/rest/v1/history?select=*&order=id.desc&limit=25", headers=HDR, timeout=10)
            if rh.status_code == 200:
                h_col.controls.clear()
                for h in rh.json():
                    is_in = h["action_type"] in ("Кирим", "Приход")
                    h_col.controls.append(ft.Container(padding=10, bgcolor="white", border_radius=10, content=ft.Row([
                        ft.Column([ft.Text(h["product_name"], weight="bold"), ft.Text(f"{h['action_type']} • {h['reason'] or ''}", size=12, color="grey")], spacing=2),
                        ft.Text(f"{'+' if is_in else '-'}{h['amount']}", color="green" if is_in else "red", weight="bold")
                    ], alignment="spaceBetween")))
            msg(f"{t(1)} ({len(st['p'])})")
        except Exception as e:
            msg(f"❌ {e}", "red")

    def add_p(e):
        if not n_in.value or not st_in.value:
            return msg(t(23), "orange")
        nm, pr, am = n_in.value.strip(), float(pr_in.value or 0), float(st_in.value)
        chk = requests.get(f"{URL}/rest/v1/products?name=eq.{nm}", headers=HDR).json()
        if isinstance(chk, list) and chk:
            requests.patch(f"{URL}/rest/v1/products?name=eq.{nm}", json={"stock": float(chk[0]["stock"]) + am, "is_bought": False}, headers=HDR)
        else:
            requests.post(f"{URL}/rest/v1/products", json={"name": nm, "price": pr, "stock": am, "is_bought": False}, headers=HDR)
        requests.post(f"{URL}/rest/v1/history", json={"product_name": nm, "action_type": t(5), "amount": am, "reason": t(5)}, headers=HDR)
        n_in.value = pr_in.value = st_in.value = ""
        msg(t(24))
        load()

    def process_out(is_sale):
        if not w_dr.value or not w_am.value:
            return msg(t(25), "orange")
        nm, am = w_dr.value, float(w_am.value)
        act = t(31) if is_sale else t(15)
        rs = w_rs.value or (t(31) if is_sale else "-")
        chk = requests.get(f"{URL}/rest/v1/products?name=eq.{nm}", headers=HDR).json()
        if isinstance(chk, list) and chk and float(chk[0]["stock"]) >= am:
            ns = float(chk[0]["stock"]) - am
            requests.patch(f"{URL}/rest/v1/products?name=eq.{nm}", json={"stock": ns}, headers=HDR)
            requests.post(f"{URL}/rest/v1/history", json={"product_name": nm, "action_type": act, "amount": am, "reason": rs}, headers=HDR)
            w_am.value = w_rs.value = ""
            msg(t(26) if ns <= 2 else t(27), "orange" if ns <= 2 else "green")
            load()
        else:
            msg(t(28), "red")

    def add_b(e):
        if not bn_in.value:
            return msg(t(23), "orange")
        requests.post(f"{URL}/rest/v1/shopping_list", json={"name": bn_in.value.strip(), "note": bt_in.value.strip()}, headers=HDR)
        bn_in.value = bt_in.value = ""
        load()

    lbls = [ft.Text(size=20, weight="bold") for _ in range(5)]
    b1 = ft.Button(on_click=add_p, width=400, height=46, bgcolor=ft.Colors.BLUE_700, color="white")
    b_sale = ft.Button(on_click=lambda _: process_out(True), expand=True, height=48, bgcolor=ft.Colors.GREEN_700, color="white")
    b2 = ft.Button(on_click=lambda _: process_out(False), expand=True, height=48, bgcolor=ft.Colors.RED_600, color="white")
    b3 = ft.Button(on_click=add_b, width=400, height=44, bgcolor=ft.Colors.TEAL_600, color="white")
    navs = [ft.NavigationBarDestination(icon=ic) for ic in (ft.Icons.INVENTORY_2, ft.Icons.ADD_CIRCLE, ft.Icons.POINT_OF_SALE, ft.Icons.SHOPPING_CART, ft.Icons.HISTORY)]
    l_btn = ft.Button(height=34, bgcolor="white", color=ft.Colors.BLUE_900)

    def apply():
        s_in.hint_text = t(3)
        n_in.label, pr_in.label, st_in.label = t(9), t(10), t(11)
        w_dr.label, w_am.label, w_rs.label = t(13), t(11), t(14)
        bn_in.label, bt_in.label = t(16), t(17)
        for i in range(5):
            lbls[i].value = navs[i].label = t(i + 4)
        b1.content, b_sale.content, b2.content, b3.content = ft.Text(t(12)), ft.Text(t(31), weight="bold"), ft.Text(t(15)), ft.Text(t(18))
        l_btn.content = ft.Text("🇺🇿 ЎЗБ" if st["l"] == "uz" else "🇷🇺 РУС", weight="bold", size=12)

    def sw(e):
        st["l"] = "ru" if st["l"] == "uz" else "uz"
        apply()
        load()

    l_btn.on_click = sw
    hdr = ft.Container(padding=12, bgcolor=ft.Colors.BLUE_900, border_radius=12, content=ft.Row([
        ft.Row([ft.Icon(ft.Icons.TWO_WHEELER, color="white", size=24), ft.Text("Мото Запчаст", color="white", size=18, weight="bold")]),
        l_btn
    ], alignment="spaceBetween"))

    t1 = ft.Column([ft.Row([lbls[0], ft.IconButton(ft.Icons.REFRESH, on_click=lambda _: load())], alignment="spaceBetween"), s_in, p_col], expand=True)
    t2 = ft.Column([lbls[1], n_in, pr_in, st_in, b1], spacing=12)
    t3 = ft.Column([lbls[2], w_dr, w_am, w_rs, ft.Row([b_sale, b2], spacing=10)], spacing=12)
    t4 = ft.Column([lbls[3], ft.Row([bn_in, bt_in]), b3, b_col], expand=True)
    t5 = ft.Column([lbls[4], h_col], expand=True)
    body = ft.Container(content=t1, expand=True)
    tabs = [t1, t2, t3, t4, t5]
    page.navigation_bar = ft.NavigationBar(bgcolor="white", on_change=lambda e: (setattr(body, "content", tabs[int(e.control.selected_index)]), load()), destinations=navs)
    apply()
    page.add(hdr, msg_txt, body)
    load()

ft.run(main)
