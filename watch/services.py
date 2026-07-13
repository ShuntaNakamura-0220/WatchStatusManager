from typing import Any
from datetime import date, datetime

import requests
from django.conf import settings


TMDB_BASE_URL = 'https://api.themoviedb.org/3'
TMDB_IMAGE_BASE_URL = 'https://image.tmdb.org/t/p/w500'


def get_upcoming_movies(limit: int = 20) -> list[dict[str, Any]]:
    """
    TMDBから公開予定の映画を取得する。
    取得に失敗した場合は空のリストを返す。
    """

    if not settings.TMDB_ACCESS_TOKEN:
        return []

    url = f'{TMDB_BASE_URL}/movie/upcoming'

    headers = {
        'Authorization': f'Bearer {settings.TMDB_ACCESS_TOKEN}',
        'accept': 'application/json',
    }

    params = {
        'language': 'ja-JP',
        'region': 'JP',
        'page': 1,
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=5,
        )
        response.raise_for_status()
    except requests.RequestException as error:
        print(f'TMDB request failed: {error}')
        return []

    results = response.json().get('results', [])

    today = date.today()
    upcoming_results = []

    for item in results:
        release_date_text = item.get('release_date')

        if not release_date_text:
            continue

        try:
            release_date = datetime.strptime(
                release_date_text,
                '%Y-%m-%d'
            ).date()
        except ValueError:
            continue

        if release_date >= today:
            upcoming_results.append(item)

    upcoming_results.sort(
        key = lambda movie: movie.get('release_date') or '9999-12-31'
    )

    movies = []

    for item in upcoming_results[:limit]:
        poster_path = item.get('poster_path')

        movies.append({
            'external_id': item.get('id'),
            'title': (
                item.get('title')
                or item.get('original_title')
                or 'Unknown Title'
            ),
            'release_date': item.get('release_date') or '',
            'poster_url': (
                f'{TMDB_IMAGE_BASE_URL}{poster_path}'
                if poster_path
                else ''
            ),
            'category': 'Movie',
        })

    return movies