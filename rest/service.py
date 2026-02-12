from pydantic import BaseModel, Field
import httpx


class Chat(BaseModel):
    model: str
    temperature: float | None = Field(ge=0.0, le=1.0, default=0.7)
    messages: list[dict[str, str]]


class LLMClient:
    def __init__(self, root_url: str) -> None:
        self.client = httpx.Client(verify=True)
        self.root_url = root_url

    def _generate_request(self, chat: Chat) -> tuple[dict, dict, str]:
        headers = {
            "accept": "application/json",
            "Content-Type": "application/json",
        }

        body = {
            "model": chat.model,
            "messages": chat.messages,
            "stream": False,
            "options": {"temperature": chat.temperature},
        }

        route = f"http://{self.root_url}/api/chat"
        return headers, body, route

    def post(self, chat: Chat):
        headers, body, route = self._generate_request(chat=chat)

        try:
            response = self.client.post(
                url=route, headers=headers, json=body, timeout=180.0
            )
            response.raise_for_status()
        except httpx.RequestError as exc:
            print(f"An error occured while requesting {exc.request.url!r}")
            raise
        except httpx.HTTPStatusError as exc:
            print(
                f"Error response {exc.response_status_code} while requesting {exc.request.url!r}."
            )
            raise

        return response


client = LLMClient(root_url="localhost:11434")
