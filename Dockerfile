FROM opensearchproject/opensearch:2.11.0

# Install analysis plugins
RUN /usr/share/opensearch/bin/opensearch-plugin install analysis-kuromoji && \
    /usr/share/opensearch/bin/opensearch-plugin install analysis-icu
