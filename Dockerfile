FROM odoo:19.0

USER root

# Install system dependencies and the qifparse Python package that's required for base_accounting_kit
RUN apt-get update && apt-get install -y --no-install-recommends python3-dev python3-pip gcc \
    && pip3 install --break-system-packages qifparse \
    && apt-get purge -y python3-dev gcc \
    && apt-get autoremove -y \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

USER odoo