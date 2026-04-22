export type TaskItem = {
  id: string;
  dealer_name: string;
  channel_type: string;
  topic_title: string;
  status: string;
  provider_code: string | null;
  model_code: string | null;
  current_text: string | null;
  updated_at: string;
};

const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";

export async function getTasks(): Promise<TaskItem[]> {
  const response = await fetch(`${API_BASE}/tasks`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error("Failed to load tasks");
  }
  return response.json();
}
