import flet as ft
import requests
from urllib.parse import quote

URL = "https://gsncqxhsgodwxhdpczwn.supabase.co"
KEY = "sb_publishable_r4uxE6CWfr4rX_JkIzoHGA_ipj44Dq6"
HDR = {"apikey": KEY, "Authorization": f"Bearer {KEY}", "Content-Type": "application/json"}

TXT = {
    "uz": ["Юкланмоқда...", "✅ Уланди", "Омбор бўш", "Қидириш...", "Омбор", "Кирим", "Сотув / Чиқим", "Харид", "Қарздорлар", "Тарих",
           "Товар номи", "Нархи", "Миқдори", "Омборга қўшиш", "Рўйхатдан товарни танланг", "Сабаби (Брак / Ишлатилди)", "Ҳисобдан чиқариш",
           "Харид номи", "Изоҳ / Сони", "Рўйхатга қўшиш", "⚠️ Сотиб олиш керак (<= 2):", "✅ Олинган (кутилмоқда):",
           "📝 Қўшимча харидлар:", "та", "⚠️ Майдонларни тўлдиринг!", "✅ Қўшилди!", "⚠️ Рўйхатдан товарни танланг!",
           "⚠️ Кам қолди -> Харидга тушди!", "✅ Бажарилди!", "❌ Товар кам!", "✅ Олинди!", "Қайтарилди!", "Сотилди",
           "Мавжуд товарни танланг", "🗑️ Ўчирилди!", "Иловага кириш коди", "Кириш", "❌ Код нотўғри!",
           "Паролларни ўзгартириш", "Сақлаш", "✅ Пароллар сақланди!", "🔒 Омбор ҳимояланган", "Омбор кодини киритинг",
           "Очиш", "1-код: Кириш", "2-код: Омбор", "Танланди: ", "Товарни таҳрирлаш", "✅ Янгиланди!",
           "Қарздор исми", "Қарз суммаси", "Нима олди / Изоҳ", "Қарзга қўшиш", "Жами: "],
    "ru": ["Загрузка...", "✅ Подключено", "Склад пуст", "Поиск...", "Склад", "Приход", "Продажа / Спис.", "Закуп", "Должники", "История",
           "Название товара", "Цена", "Количество", "Добавить", "Выберите товар из списка", "Причина (Брак / Расход)", "Списать товар",
           "Что купить", "Примечание", "В список", "⚠️ Нужно купить (<= 2):", "✅ Куплено (ожидает):",
           "📝 Доп. покупки:", "шт", "⚠️ Заполните поля!", "✅ Добавлено!", "⚠️ Нажмите на товар в списке!",
           "⚠️ Мало -> в Закуп!", "✅ Выполнено!", "❌ Недостаточно!", "✅ Куплено!", "Возвращено!", "Продано",
           "Выберите существующий товар", "🗑️ Удалено!", "Код входа в приложение", "Войти", "❌ Неверный код!",
           "Изменить пароли", "Сохранить", "✅ Пароли сохранены!", "🔒 Склад защищен", "Введите код Склада",
           "Открыть", "1-код: Вход", "2-код: Склад", "Выбрано: ", "Изменить товар", "✅ Обновлено!",
           "Имя должника", "Сумма долга", "Что взял / Прим.", "Добавить долг", "Итого: "]
}

def main(page: ft.Page):
    st = {"l": "uz", "p": [], "pin": "1234", "apin": "0000", "unlocked": False, "admin": False, "tab": 2, "sel": None, "ed": None}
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
    s_col = ft.Column(spacing=6, scroll=ft.ScrollMode.AUTO, expand=True)
    h_col = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)
    b_col = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)
    d_col = ft.Column(spacing=8, scroll=ft.ScrollMode.AUTO, expand=True)

    s_in = ft.TextField(prefix_icon=ft.Icons.SEARCH, bgcolor="white", height=45, on_change=lambda _: draw_p())
    in_dr = ft.Dropdown(bgcolor="white")
    n_in = ft.TextField(bgcolor="white")
    pr_in = ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white", expand=True)
    pr_cur = ft.Dropdown(value="сом", width=95, bgcolor="white", options=[ft.dropdown.Option("сом"), ft.dropdown.Option("$")])
    st_in = ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white")
    ws_in = ft.TextField(prefix_icon=ft.Icons.SEARCH, bgcolor="white", height=45, on_change=lambda _: draw_s())
    sel_lbl = ft.Text(t(14), size=14, weight="bold", color=ft.Colors.BLUE_900)
    w_am = ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white", width=110)
    w_rs = ft.TextField(bgcolor="white", expand=True)
    bn_in = ft.TextField(expand=True, bgcolor="white")
    bt_in = ft.TextField(width=110, bgcolor="white")

    dn_in = ft.TextField(bgcolor="white")
    da_in = ft.TextField(expand=True, keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white")
    d_cur = ft.Dropdown(value="сом", width=95, bgcolor="white", options=[ft.dropdown.Option("сом"), ft.dropdown.Option("$")])
    dnt_in = ft.TextField(bgcolor="white")
    tot_debt = ft.Text("", size=13, weight="bold", color=ft.Colors.RED_800)

    ed_n = ft.TextField(bgcolor="white")
    ed_p = ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white", expand=True)
    ed_c = ft.Dropdown(value="сом", width=90, bgcolor="white", options=[ft.dropdown.Option("сом"), ft.dropdown.Option("$")])
    ed_s = ft.TextField(keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white")
    edit_dlg = ft.AlertDialog(title=ft.Text(t(47)), content=ft.Column([ed_n, ft.Row([ed_p, ed_c], spacing=6), ed_s], tight=True, spacing=8), actions=[ft.Button(t(39), on_click=lambda e: save_edit())])

    def open_edit(p):
        st["ed"] = p["id"]
        edit_dlg.title = ft.Text(t(47))
        ed_n.label, ed_p.label, ed_s.label = t(10), t(11), t(12)
        ed_n.value, ed_p.value, ed_s.value = str(p["name"]), str(p["price"]), str(p["stock"])
        ed_c.value = p.get("currency") or "сом"
        edit_dlg.actions[0].content = ft.Text(t(39))
        edit_dlg.open = True
        page.update()

    def save_edit():
        if not st["ed"] or not ed_n.value:
            return
        ns = float(ed_s.value or 0)
        upd = {"name": ed_n.value.strip(), "price": float(ed_p.value or 0), "currency": ed_c.value or "сом", "stock": ns}
        if ns > 2:
            upd["is_bought"] = False
        requests.patch(f"{URL}/rest/v1/products?id=eq.{st['ed']}", json=upd, headers=HDR)
        edit_dlg.open = False
        msg(t(48))
        load()

    def fetch_pin():
        try:
            r = requests.get(f"{URL}/rest/v1/app_settings?id=eq.1", headers=HDR, timeout=8)
            if r.status_code == 200 and r.json():
                st["pin"] = str(r.json()[0].get("pin_code") or "1234")
                st["apin"] = str(r.json()[0].get("admin_pin") or "0000")
        except Exception:
            pass

    def del_prod(pid):
        requests.delete(f"{URL}/rest/v1/products?id=eq.{pid}", headers=HDR)
        msg(t(34), "red")
        load()

    def del_debt(did):
        requests.delete(f"{URL}/rest/v1/debtors?id=eq.{did}", headers=HDR)
        msg(t(34), "green")
        load()

    def set_bgt(pid, val):
        requests.patch(f"{URL}/rest/v1/products?id=eq.{pid}", json={"is_bought": val}, headers=HDR)
        msg(t(30) if val else t(31))
        load()

    def del_b(bid):
        requests.delete(f"{URL}/rest/v1/shopping_list?id=eq.{bid}", headers=HDR)
        load()

    def pick_s(p):
        st["sel"] = p["id"]
        sel_lbl.value = f"{t(46)}{p['name']} ({p['stock']} {t(23)})"
        draw_s()

    def draw_s():
        s_col.controls.clear()
        q = (ws_in.value or "").strip().lower()
        items = [p for p in st["p"] if q in p["name"].lower()]
        if not items:
            s_col.controls.append(ft.Text(t(2), color="grey"))
        for p in items:
            ok = st["sel"] == p["id"]
            cur = p.get("currency") or "сом"
            s_col.controls.append(ft.Container(padding=10, bgcolor=ft.Colors.BLUE_100 if ok else "white", border_radius=10, border=ft.Border.all(2, ft.Colors.BLUE_700) if ok else None, on_click=lambda e, x=p: pick_s(x), content=ft.Row([
                ft.Column([ft.Text(p["name"], size=15, weight="bold"), ft.Text(f"{t(11)}: {float(p['price']):,.2f} {cur}" if cur == "$" else f"{t(11)}: {float(p['price']):,.0f} {cur}", size=12, color="grey")], spacing=1, expand=True),
                ft.Text(f"{p['stock']} {t(23)}", weight="bold", color=ft.Colors.RED_700 if float(p["stock"]) <= 2 else ft.Colors.BLUE_800)
            ], alignment="spaceBetween")))
        page.update()

    def draw_p():
        p_col.controls.clear()
        q = (s_in.value or "").strip().lower()
        items = [p for p in st["p"] if q in p["name"].lower()]
        if not items:
            p_col.controls.append(ft.Text(t(2), color="grey"))
        for p in items:
            low = float(p["stock"]) <= 2 and not p.get("is_bought")
            cur = p.get("currency") or "сом"
            bg = ft.Colors.RED_50 if low else (ft.Colors.GREEN_50 if p.get("is_bought") else ft.Colors.BLUE_50)
            cl = ft.Colors.RED_700 if low else (ft.Colors.GREEN_700 if p.get("is_bought") else ft.Colors.BLUE_800)
            p_col.controls.append(ft.Container(padding=10, bgcolor="white", border_radius=12, content=ft.Row([
                ft.Column([ft.Text(p["name"], size=15, weight="bold"), ft.Text(f"{t(11)}: {float(p['price']):,.2f} {cur}" if cur == "$" else f"{t(11)}: {float(p['price']):,.0f} {cur}", size=12, color="grey")], spacing=2, expand=True),
                ft.Row([
                    ft.Container(padding=7, bgcolor=bg, border_radius=8, content=ft.Text(f"{p['stock']} {t(23)}", weight="bold", color=cl, size=13)),
                    ft.IconButton(ft.Icons.EDIT_OUTLINED, icon_color=ft.Colors.BLUE_700, on_click=lambda e, x=p: open_edit(x)),
                    ft.IconButton(ft.Icons.DELETE_OUTLINE, icon_color="red", on_click=lambda e, i=p["id"]: del_prod(i))
                ], spacing=0)
            ], alignment="spaceBetween")))
        page.update()

    def load():
        if not st["unlocked"]:
            return
        try:
            r = requests.get(f"{URL}/rest/v1/products?select=*&order=id.desc", headers=HDR, timeout=10)
            if r.status_code != 200:
                return msg(f"Error {r.status_code}", "red")
            st["p"] = r.json()
            draw_p()
            draw_s()
            opts = [ft.dropdown.Option(key=str(p["id"]), text=f"{p['name']} ({p['stock']})") for p in st["p"]]
            in_dr.options = [ft.dropdown.Option(key="", text="---")] + opts
            b_col.controls.clear()
            for p in [x for x in st["p"] if float(x["stock"]) <= 2 and not x.get("is_bought")]:
                b_col.controls.append(ft.Container(padding=10, bgcolor=ft.Colors.RED_50, border_radius=10, content=ft.Row([ft.Text(f"⚠️ {p['name']} ({p['stock']})", color=ft.Colors.RED_900, weight="bold"), ft.IconButton(ft.Icons.CHECK_CIRCLE, icon_color="green", on_click=lambda e, i=p["id"]: set_bgt(i, True))], alignment="spaceBetween")))
            for p in [x for x in st["p"] if float(x["stock"]) <= 2 and x.get("is_bought")]:
                b_col.controls.append(ft.Container(padding=10, bgcolor=ft.Colors.GREEN_50, border_radius=10, content=ft.Row([ft.Text(f"✅ {p['name']} ({p['stock']})", color=ft.Colors.GREEN_900, weight="bold"), ft.IconButton(ft.Icons.UNDO, icon_color="grey", on_click=lambda e, i=p["id"]: set_bgt(i, False))], alignment="spaceBetween")))
            rb = requests.get(f"{URL}/rest/v1/shopping_list?select=*&order=id.desc", headers=HDR, timeout=10)
            if rb.status_code == 200:
                for it in rb.json():
                    b_col.controls.append(ft.Container(padding=10, bgcolor="white", border_radius=10, content=ft.Row([ft.Text(f"📝 {it['name']} ({it['note'] or ''})"), ft.IconButton(ft.Icons.DELETE_OUTLINE, icon_color="red", on_click=lambda e, i=it["id"]: del_b(i))], alignment="spaceBetween")))

            rd = requests.get(f"{URL}/rest/v1/debtors?select=*&order=id.desc", headers=HDR, timeout=10)
            if rd.status_code == 200:
                d_col.controls.clear()
                sum_som, sum_usd = 0, 0
                for d in rd.json():
                    amt = float(d.get("amount") or 0)
                    cur = d.get("currency") or "сом"
                    if cur == "$":
                        sum_usd += amt
                    else:
                        sum_som += amt
                    d_col.controls.append(ft.Container(padding=12, bgcolor="white", border_radius=12, content=ft.Row([
                        ft.Column([
                            ft.Text(d["name"], size=16, weight="bold"),
                            ft.Text(f"{amt:,.2f} {cur} • {d.get('note') or ''}" if cur == "$" else f"{amt:,.0f} {cur} • {d.get('note') or ''}", size=13, color=ft.Colors.RED_700, weight="w500")
                        ], spacing=2, expand=True),
                        ft.IconButton(ft.Icons.DELETE_OUTLINE, icon_color="red", on_click=lambda e, i=d["id"]: del_debt(i))
                    ], alignment="spaceBetween")))
                tot_debt.value = f"{t(53)}{sum_som:,.0f} сом | {sum_usd:,.2f} $"

            rh = requests.get(f"{URL}/rest/v1/history?select=*&order=id.desc&limit=25", headers=HDR, timeout=10)
            if rh.status_code == 200:
                h_col.controls.clear()
                for h in rh.json():
                    ok = h["action_type"] in ("Кирим", "Приход")
                    h_col.controls.append(ft.Container(padding=10, bgcolor="white", border_radius=10, content=ft.Row([ft.Column([ft.Text(h["product_name"], weight="bold"), ft.Text(f"{h['action_type']} • {h['reason'] or ''}", size=12, color="grey")], spacing=2), ft.Text(f"{'+' if ok else '-'}{h['amount']}", color="green" if ok else "red", weight="bold")], alignment="spaceBetween")))
            msg(f"{t(1)} ({len(st['p'])})")
        except Exception as e:
            msg(f"❌ {e}", "red")

    def add_p(e):
        if not st_in.value or (not in_dr.value and not n_in.value):
            return msg(t(24), "orange")
        am, pr, cur = float(st_in.value), float(pr_in.value or 0), pr_cur.value or "сом"
        if in_dr.value:
            pid = int(in_dr.value)
            prod = next(x for x in st["p"] if x["id"] == pid)
            nm = prod["name"]
            upd = {"stock": float(prod["stock"]) + am, "is_bought": False}
            if pr > 0:
                upd["price"] = pr
                upd["currency"] = cur
            requests.patch(f"{URL}/rest/v1/products?id=eq.{pid}", json=upd, headers=HDR)
        else:
            nm = n_in.value.strip()
            chk = requests.get(f"{URL}/rest/v1/products?name=eq.{quote(nm)}", headers=HDR).json()
            if isinstance(chk, list) and chk:
                requests.patch(f"{URL}/rest/v1/products?id=eq.{chk[0]['id']}", json={"stock": float(chk[0]["stock"]) + am, "is_bought": False}, headers=HDR)
            else:
                requests.post(f"{URL}/rest/v1/products", json={"name": nm, "price": pr, "currency": cur, "stock": am, "is_bought": False}, headers=HDR)
        requests.post(f"{URL}/rest/v1/history", json={"product_name": nm, "action_type": t(5), "amount": am, "reason": t(5)}, headers=HDR)
        in_dr.value = n_in.value = pr_in.value = st_in.value = ""
        msg(t(25))
        load()

    def out_p(sale):
        if not st["sel"] or not w_am.value:
            return msg(t(26), "orange")
        pid, am = int(st["sel"]), float(w_am.value)
        prod = next(x for x in st["p"] if x["id"] == pid)
        if float(prod["stock"]) >= am:
            ns = float(prod["stock"]) - am
            requests.patch(f"{URL}/rest/v1/products?id=eq.{pid}", json={"stock": ns}, headers=HDR)
            requests.post(f"{URL}/rest/v1/history", json={"product_name": prod["name"], "action_type": t(32) if sale else t(16), "amount": am, "reason": w_rs.value or "-"}, headers=HDR)
            w_am.value = w_rs.value = ""
            st["sel"] = None
            sel_lbl.value = t(14)
            msg(t(27) if ns <= 2 else t(28), "orange" if ns <= 2 else "green")
            load()
        else:
            msg(t(29), "red")

    def add_b(e):
        if not bn_in.value:
            return msg(t(24), "orange")
        requests.post(f"{URL}/rest/v1/shopping_list", json={"name": bn_in.value.strip(), "note": bt_in.value.strip()}, headers=HDR)
        bn_in.value = bt_in.value = ""
        load()

    def add_d(e):
        if not dn_in.value:
            return msg(t(24), "orange")
        requests.post(f"{URL}/rest/v1/debtors", json={
            "name": dn_in.value.strip(),
            "amount": float(da_in.value or 0),
            "currency": d_cur.value or "сом",
            "note": dnt_in.value.strip()
        }, headers=HDR)
        dn_in.value = da_in.value = dnt_in.value = ""
        msg(t(25))
        load()

    lbls = [ft.Text(size=20, weight="bold") for _ in range(6)]
    b1 = ft.Button(on_click=add_p, width=400, height=46, bgcolor=ft.Colors.BLUE_700, color="white")
    bs = ft.Button(on_click=lambda _: out_p(True), expand=True, height=46, bgcolor=ft.Colors.GREEN_700, color="white")
    b2 = ft.Button(on_click=lambda _: out_p(False), expand=True, height=46, bgcolor=ft.Colors.RED_600, color="white")
    b3 = ft.Button(on_click=add_b, width=400, height=44, bgcolor=ft.Colors.TEAL_600, color="white")
    bd = ft.Button(on_click=add_d, width=400, height=44, bgcolor=ft.Colors.DEEP_ORANGE_700, color="white")
    navs = [ft.NavigationBarDestination(icon=ic) for ic in (ft.Icons.INVENTORY_2, ft.Icons.ADD_CIRCLE, ft.Icons.POINT_OF_SALE, ft.Icons.SHOPPING_CART, ft.Icons.PEOPLE, ft.Icons.HISTORY)]
    l_btn = ft.Button(height=34, bgcolor="white", color=ft.Colors.BLUE_900)

    p1_ed = ft.TextField(password=True, can_reveal_password=True, keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white")
    p2_ed = ft.TextField(password=True, can_reveal_password=True, keyboard_type=ft.KeyboardType.NUMBER, bgcolor="white")
    pin_dlg = ft.AlertDialog(title=ft.Text(t(38)), content=ft.Column([p1_ed, p2_ed], tight=True, spacing=8), actions=[ft.Button(t(39), on_click=lambda e: save_pin())])

    def save_pin():
        np1 = (p1_ed.value or "").strip() or st["pin"]
        np2 = (p2_ed.value or "").strip() or st["apin"]
        if len(np1) >= 4 and len(np2) >= 4:
            requests.patch(f"{URL}/rest/v1/app_settings?id=eq.1", json={"pin_code": np1, "admin_pin": np2}, headers=HDR)
            st["pin"], st["apin"] = np1, np2
            p1_ed.value = p2_ed.value = ""
            pin_dlg.open = False
            msg(t(40))
        page.update()

    def open_pin(e):
        if not st["admin"]:
            return msg("⚠️ Аввал «Омбор» кодини очинг!", "orange")
        pin_dlg.title = ft.Text(t(38))
        p1_ed.label, p2_ed.label = t(44), t(45)
        pin_dlg.actions[0].content = ft.Text(t(39))
        pin_dlg.open = True
        page.update()

    adm_t = ft.Text(size=18, weight="bold")
    adm_in = ft.TextField(password=True, can_reveal_password=True, keyboard_type=ft.KeyboardType.NUMBER, text_align="center", width=220, bgcolor="white")
    adm_b = ft.Button(width=220, height=45, bgcolor=ft.Colors.ORANGE_800, color="white")

    def unlock_adm(e):
        fetch_pin()
        if (adm_in.value or "").strip() == st["apin"]:
            st["admin"] = True
            adm_in.value = ""
            show_tab(st["tab"])
        else:
            msg(t(37), "red")

    adm_b.on_click = unlock_adm
    adm_view = ft.Column([ft.Container(height=40), ft.Icon(ft.Icons.ADMIN_PANEL_SETTINGS, size=55, color=ft.Colors.ORANGE_800), adm_t, adm_in, adm_b], horizontal_alignment="center", spacing=12)

    lk_t = ft.Text(size=20, weight="bold")
    pin_in = ft.TextField(password=True, can_reveal_password=True, keyboard_type=ft.KeyboardType.NUMBER, text_align="center", width=220, bgcolor="white")
    lk_err = ft.Text("", color="red", weight="bold")
    lk_b = ft.Button(width=220, height=46, bgcolor=ft.Colors.BLUE_900, color="white")

    def apply():
        s_in.hint_text = ws_in.hint_text = t(3)
        in_dr.label, n_in.label, pr_in.label, st_in.label = t(33), t(10), t(11), t(12)
        w_am.label, w_rs.label, bn_in.label, bt_in.label = t(12), t(15), t(17), t(18)
        dn_in.label, da_in.label, dnt_in.label = t(49), t(50), t(51)
        if not st["sel"]:
            sel_lbl.value = t(14)
        for i in range(6):
            lbls[i].value = navs[i].label = t(i + 4)
        b1.content = ft.Text(t(13))
        bs.content = ft.Text(t(32), weight="bold")
        b2.content = ft.Text(t(16))
        b3.content = ft.Text(t(19))
        bd.content = ft.Text(t(52), weight="bold")
        l_btn.content = ft.Text("🇺🇿 ЎЗБ" if st["l"] == "uz" else "🇷🇺 РУС", weight="bold", size=12)
        lk_t.value = t(35)
        lk_b.content = ft.Text(t(36), weight="bold")
        adm_t.value, adm_in.label = t(41), t(42)
        adm_b.content = ft.Text(t(43), weight="bold")

    def sw(e):
        st["l"] = "ru" if st["l"] == "uz" else "uz"
        apply()
        load()
        page.update()

    l_btn.on_click = sw
    hdr = ft.Container(padding=12, bgcolor=ft.Colors.BLUE_900, border_radius=12, content=ft.Row([
        ft.Row([ft.Icon(ft.Icons.TWO_WHEELER, color="white", size=24), ft.Text("Мото Запчаст", color="white", size=18, weight="bold")]),
        ft.Row([ft.IconButton(ft.Icons.KEY, icon_color="white", on_click=open_pin), l_btn], spacing=4)
    ], alignment="spaceBetween"))

    t1 = ft.Column([ft.Row([lbls[0], ft.IconButton(ft.Icons.REFRESH, on_click=lambda _: load())], alignment="spaceBetween"), s_in, p_col], expand=True)
    t2 = ft.Column([lbls[1], in_dr, n_in, ft.Row([pr_in, pr_cur], spacing=8), st_in, b1], spacing=10)
    t3 = ft.Column([ft.Row([lbls[2], ft.IconButton(ft.Icons.REFRESH, on_click=lambda _: load())], alignment="spaceBetween"), ws_in, s_col, ft.Container(padding=8, bgcolor="white", border_radius=10, content=ft.Column([sel_lbl, ft.Row([w_am, w_rs], spacing=8), ft.Row([bs, b2], spacing=8)], spacing=8))], expand=True, spacing=8)
    t4 = ft.Column([lbls[3], ft.Row([bn_in, bt_in]), b3, b_col], expand=True)
    t5 = ft.Column([ft.Row([lbls[4], tot_debt], alignment="spaceBetween"), dn_in, ft.Row([da_in, d_cur], spacing=8), dnt_in, bd, d_col], expand=True, spacing=8)
    t6 = ft.Column([lbls[5], h_col], expand=True)
    tabs = [t1, t2, t3, t4, t5, t6]
    body = ft.Container(content=t3, expand=True)

    def show_tab(idx):
        st["tab"] = idx
        if idx in (0, 1) and not st["admin"]:
            body.content = adm_view
            page.update()
        else:
            body.content = tabs[idx]
            load()

    nav = ft.NavigationBar(selected_index=2, bgcolor="white", on_change=lambda e: show_tab(int(e.control.selected_index)), destinations=navs)

    def try_lk(e):
        fetch_pin()
        if (pin_in.value or "").strip() == st["pin"]:
            st["unlocked"] = True
            page.controls.clear()
            page.navigation_bar = nav
            page.overlay.extend([pin_dlg, edit_dlg])
            page.add(hdr, msg_txt, body)
            show_tab(2)
        else:
            lk_err.value = t(37)
            page.update()

    lk_b.on_click = try_lk
    apply()
    fetch_pin()
    page.add(ft.Column([ft.Container(height=60), ft.Icon(ft.Icons.LOCK_OUTLINE, size=60, color=ft.Colors.BLUE_900), lk_t, pin_in, lk_b, lk_err, l_btn], horizontal_alignment="center", spacing=15))

ft.run(main)
