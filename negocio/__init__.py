"""Operaciones de negocio para comunicarse con JSONPlaceholder."""

from negocio.negocio_posts import (
    get_posts,
    get_post_by_id,
    post_posts,
    update_post,
    delete_post
)

from negocio.negocio_comments import (
    get_comments,
    get_comments_by_id
)