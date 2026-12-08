def build_episodes(
    anime_url: str,
    episode_count: int,
    url_pattern: str | None = None,
) -> dict[str, str]:
    """
    Build {episode_label: url}.
    - If `url_pattern` is provided (e.g. "https://example.com/watch/slug?ep={ep}"),
      it formats `{ep}` for each episode from 1 to `episode_count`.
    - If `url_pattern` is None, it falls back to `anime_url` instead of guessing a 404 URL.
    """
    episodes: dict[str, str] = {}
    for ep in range(1, episode_count + 1):
        label = f"{ep} серія"
        if url_pattern:
            episodes[label] = url_pattern.format(ep=ep)
        else:
            episodes[label] = anime_url
    return episodes


ANIME_DB = {
    "chainsaw_man": {
        "title": "🪚 Людина-бензопила (Chainsaw Man)",
        "genre": "Екшн, Дарк-фентезі, Сьонен",
        "rating": "⭐ 8.6 / 10",
        "poster": "https://upload.wikimedia.org/wikipedia/en/2/24/Chainsawman.jpg",
        "anime_url": "https://anitube.in.ua/4110-lyudina-benzopila.html",
        "description": (
            "Денджі — бідний хлопець, який вимушений віддавати борги покійного батька "
            "якудзі, полюючи на демонів разом зі своїм псом-демоном Почітою."
        ),
        # Paste real copied URLs here if you have them:
        "episodes": {
            "1 серія — Пес і бензопила": "https://anitube.in.ua/4110-lyudina-benzopila.html",
            "2 серія — Прибуття в Токіо": "https://anitube.in.ua/4110-lyudina-benzopila.html",
            "3 серія — Доля Нявко": "https://anitube.in.ua/4110-lyudina-benzopila.html",
        },
    },
    "frieren": {
        "title": "🪄 Проводжальниця Фрірен (Frieren)",
        "genre": "Пригоди, Драма, Фентезі",
        "rating": "⭐ 9.3 / 10",
        "poster": "https://upload.wikimedia.org/wikipedia/en/6/60/Sousou_no_Frieren_volume_1_cover.jpg",
        "anime_url": "https://anitube.in.ua/5663-frren-scho-provodzhaye-v-ostannyu-put-2-sezon.html",
        "description": (
            "Після десятирічної подорожі та перемоги над Королем Демонів ельфійка-маг "
            "Фрірен намагається зрозуміти швидкоплинність людського життя."
        ),
        # Safe fallback: uses `anime_url` until you set a verified `url_pattern`
        "episodes": build_episodes(
            anime_url="https://anitube.in.ua/5663-frren-scho-provodzhaye-v-ostannyu-put-2-sezon.html",
            episode_count=3,
            url_pattern=None,
        ),
    },
    "cyberpunk": {
        "title": "🦾 Кіберпанк: Ті, що біжать по краю",
        "genre": "Sci-Fi, Кіберпанк, Екшн",
        "rating": "⭐ 8.7 / 10",
        "poster": "https://upload.wikimedia.org/wikipedia/en/4/45/Cyberpunk_Edgerunners_poster.jpg",
        "anime_url": "https://anitube.in.ua/1738-kber-msto-edo-808.html",
        "description": (
            "Вуличний хлопець Девід намагається вижити у Найт-Сіті — місті майбутнього, "
            "одержимому технологіями та модифікаціями тіла."
        ),
        # Example with a verified pattern (replace with a real working URL format):
        "episodes": build_episodes(
            anime_url="https://anitube.in.ua/1738-kber-msto-edo-808.html",
            episode_count=3,
            url_pattern=None,
        ),
    },
}