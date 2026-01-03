
# Odoo Docker setup + tp_gestion_badges module

This repository contains a Docker Compose setup for running Odoo with a custom addon module `tp_gestion_badges`.

## Overview

- **Purpose:** Provide a reproducible Odoo development environment and include the `tp_gestion_badges` addon that manages badge assignments.
- **Stack:** Odoo (inside Docker), PostgreSQL (via Docker Compose).

## Repository structure

- `docker-compose.yml` - Docker Compose services for Odoo and PostgreSQL.
- `config/odoo.conf` - Odoo configuration file used by the container.
- `addons/` - Local Odoo addons folder mounted into the container.
	- `tp_gestion_badges/` - Custom module. Key files:
		- `__manifest__.py` - Module manifest
		- `models/` - Python models (`badge.py`, `assignment.py`)
		- `views/` - XML views and menu definitions
		- `data/init_data.xml` - Initial demo/sample data

## Prerequisites

- Docker
- Docker Compose (v1 or v2 compatible)

## Quick start

1. From the repository root, start the services:

```bash
docker-compose up -d
```

2. View logs (helpful during first-run/module install):

```bash
docker-compose logs -f odoo
```

3. Enter the running Odoo container shell if needed:

```bash
docker-compose exec odoo bash
```

4. Open Odoo in your browser at http://localhost:8069 and create/login to your database.

## Installing the `tp_gestion_badges` module

1. In Odoo's Apps menu, enable developer mode (if not already enabled).
2. Update the Apps list (Apps -> Update Apps List).
3. Search for `tp_gestion_badges` and install it.

The module includes initial sample data in `addons/tp_gestion_badges/data/init_data.xml` which will populate demo badges and assignments when installed, if configured in the manifest.

## Configuration

- Edit `config/odoo.conf` to change Odoo settings used by the container.
- Local addons are mounted from the repository `addons/` directory, so changes on the host are reflected inside the container.

## Development notes

- To iterate on the module, edit files under `addons/tp_gestion_badges/` and refresh modules in Odoo (or restart the container for some changes).
- To run Python/ORM checks or open an interactive shell, use:

```bash
docker-compose exec odoo bash
# inside container
odoo shell -d <your_db_name>
```

## Useful Docker commands

```bash
docker-compose up -d         # start services
docker-compose down         # stop and remove containers
docker-compose restart odoo # restart only odoo service
docker-compose logs -f odoo # stream odoo logs
```

## Contributing

- Fork and open a pull request with changes to the `tp_gestion_badges` addon.
- Please include clear descriptions and, when applicable, sample data or steps to reproduce.

## License & Authors

Specify your project license here (e.g., MIT, AGPLv3) and list contributors.


