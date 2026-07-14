from datetime import date, datetime
from typing import Any

import requests
from django.conf import settings


TMDB_BASE_URL = 'https://api.themoviedb.org/3'
TMDB_IMAGE_BASE_URL = 'https://image.tmdb.org/t/p/w500'


def _get_tmdb_headers():
    return {
        'Authorization': f'Bearer {settings.TMDB_ACCESS_TOKEN}',
        'accept': 'application/json',
    }


def _get_tmdb_releases(endpoint, params, title_fields, date_field, category, media_type, limit):

    if not settings.TMDB_ACCESS_TOKEN:
        return []

    url = f'{TMDB_BASE_URL}{endpoint}'

    try:
        response = requests.get(
            url,
            headers=_get_tmdb_headers(),
            params=params,
            timeout=5,
        )
        response.raise_for_status()
    except requests.RequestException as error:
        print(f'TMDB request failed: {error}')
        return []

    today = date.today()
    results = response.json().get('results', [])
    releases = []

    for item in results:
        release_date_text = item.get(date_field)

        if not release_date_text:
            continue

        try:
            release_date = datetime.strptime(
                release_date_text,
                '%Y-%m-%d',
            ).date()
        except ValueError:
            continue

        if release_date < today:
            continue

        title = 'Unknown Title'

        for field in title_fields:
            if item.get(field):
                title = item[field]
                break

        poster_path = item.get('poster_path')
        external_id = item.get('id')

        releases.append({
            'external_id': external_id,
            'title': title,
            'release_date': release_date_text,
            'poster_url': (
                f'{TMDB_IMAGE_BASE_URL}{poster_path}'
                if poster_path
                else ''
            ),
            'detail_url': (
                f'https://www.themoviedb.org/{media_type}/{external_id}'
                if external_id
                else ''
            ),
            'category': category,
        })

    releases.sort(
        key=lambda release: release['release_date']
    )

    return releases[:limit]


def get_upcoming_movies(limit):
    return _get_tmdb_releases(
        endpoint='/movie/upcoming',
        params={
            'language': 'ja-JP',
            'region': 'JP',
            'page': 1,
        },
        title_fields=('title', 'original_title'),
        date_field='release_date',
        category='Movie',
        media_type='movie',
        limit=limit,
    )


def get_upcoming_dramas(limit):
    return _get_tmdb_releases(
        endpoint='/discover/tv',
        params={
            'language': 'ja-JP',
            'page': 1,
            'sort_by': 'first_air_date.asc',
            'with_original_language': 'ja',
            'with_genres': '18',
            'first_air_date.gte': date.today().strftime('%Y-%m-%d'),
            'include_adult': 'false',
        },
        title_fields=('name', 'original_name'),
        date_field='first_air_date',
        category='Drama',
        media_type='tv',
        limit=limit,
    )