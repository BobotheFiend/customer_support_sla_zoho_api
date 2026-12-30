import requests

class ZohoDeskRepository:
    def __init__(self, config):
        self.api_base = config["api_base"]
        self.headers = {
            "orgId": config["org_id"],
            "Authorization": "Zoho-oauthtoken " + config["access_token"],
            "Content-Type": "application/json",
        }

    def get_closed_tickets(self):
        all_tickets = []
        start_index = 0
        page_size = 100

        while True:
            url = f"{self.api_base}/api/v1/tickets"
            params = {
                "status": "Closed",
                "from": start_index,
                "limit": page_size,
            }

            response = requests.get(url, headers=self.headers, params=params, timeout=30)

            if response.status_code == 204:
                break

            response.raise_for_status()
            tickets_batch = response.json().get("data", [])

            if not tickets_batch:
                break

            all_tickets.extend(tickets_batch)

            if len(tickets_batch) < page_size:
                break

            start_index = start_index + page_size

        return all_tickets

    def get_agents_lookup(self):
        agents_lookup = {}
        url = f"{self.api_base}/api/v1/agents"
        response = requests.get(url, headers=self.headers, params={"limit": 100}, timeout=30)

        if response.status_code == 204:
            return agents_lookup

        response.raise_for_status()
        agents_list = response.json().get("data", [])

        for agent in agents_list:
            agent_id = str(agent.get("id", ""))
            first_name = agent.get("firstName") or ""
            last_name = agent.get("lastName") or ""
            full_name = f"{first_name} {last_name}".strip()

            if not full_name:
                full_name = agent.get("emailId") or agent_id

            if agent_id:
                agents_lookup[agent_id] = full_name

        return agents_lookup
