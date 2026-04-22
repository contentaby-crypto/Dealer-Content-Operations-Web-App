import { TasksTable } from "@/components/tasks-table";
import { getTasks } from "@/lib/api";

export default async function HomePage() {
  const tasks = await getTasks();

  return (
    <main className="mx-auto max-w-7xl space-y-4 p-6">
      <h1 className="text-2xl font-semibold text-slate-900">Content Tasks</h1>
      <p className="text-sm text-slate-600">Core Phase 1 screen with critical statuses visible in table.</p>
      <TasksTable tasks={tasks} />
    </main>
  );
}
