def remote_jobs(client):
    # TODO: Implement


def front_end_jobs(client):
    # TODO: Implement


def quera_golden_jobs(client):
    # TODO: Implement


def extract_hits(result_set):
    return list(
        map(
            lambda row: row['_source'],
            result_set['hits']['hits'],
        )
    )
