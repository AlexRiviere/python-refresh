SERVICE_REGISTRY = {
    "auth": {"region": "us-east-1", "team": "identity", "tier": "critical"},
    "billing": {"region": "us-east-1", "team": "payments", "tier": "critical"},
    "search": {"region": "us-west-2", "team": "platform", "tier": "standard"},
    "notifications": {"region": "eu-west-1", "team": "growth", "tier": "standard"},
}


def get_service_info(service):
    return SERVICE_REGISTRY[service].copy()
