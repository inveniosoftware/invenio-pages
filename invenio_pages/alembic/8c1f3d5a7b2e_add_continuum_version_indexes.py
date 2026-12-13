# SPDX-FileCopyrightText: 2026 Graz University of Technology.
# SPDX-License-Identifier: MIT

"""Create version index."""

import sqlalchemy as sa
from alembic import op

# revision identifiers, used by Alembic.
revision = "8c1f3d5a7b2e"
down_revision = "08a5708005b7"
branch_labels = ()
depends_on = None

VERSION_TABLES = ("pages_page_version", "pages_pagelist_version")


def upgrade():
    """Create the Continuum composite indexes."""
    op.create_index(
        "ix_pages_page_version_pk_transaction_id",
        "pages_page_version",
        ["id", sa.text("transaction_id DESC")],
        unique=False,
    )
    op.create_index(
        "ix_pages_page_version_pk_validity",
        "pages_page_version",
        ["id", "transaction_id", "end_transaction_id"],
        unique=False,
    )
    op.create_index(
        "ix_pages_pagelist_version_pk_transaction_id",
        "pages_pagelist_version",
        ["id", sa.text("transaction_id DESC")],
        unique=False,
    )
    op.create_index(
        "ix_pages_pagelist_version_pk_validity",
        "pages_pagelist_version",
        ["id", "transaction_id", "end_transaction_id"],
        unique=False,
    )


def downgrade():
    """Drop the Continuum composite indexes."""
    op.drop_index(
        "ix_pages_page_version_pk_validity",
        table_name="pages_page_version",
    )
    op.drop_index(
        "ix_pages_page_version_pk_transaction_id",
        table_name="pages_page_version",
    )
    op.drop_index(
        "ix_pages_pagelist_version_pk_validity",
        table_name="pages_pagelist_version",
    )
    op.drop_index(
        "ix_pages_pagelist_version_pk_transaction_id",
        table_name="pages_pagelist_version",
    )
