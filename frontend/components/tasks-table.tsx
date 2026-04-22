import { TaskItem } from "@/lib/api";

const tableCell = "border-b border-slate-200 px-3 py-2 text-sm text-slate-800";

export function TasksTable({ tasks }: { tasks: TaskItem[] }) {
  return (
    <div className="overflow-x-auto rounded-lg border border-slate-200 bg-white">
      <table className="min-w-full border-collapse">
        <thead className="bg-slate-50 text-left text-xs uppercase text-slate-500">
          <tr>
            <th className="px-3 py-2">Dealer</th>
            <th className="px-3 py-2">Channel</th>
            <th className="px-3 py-2">Topic</th>
            <th className="px-3 py-2">Status</th>
            <th className="px-3 py-2">Provider/Model</th>
            <th className="px-3 py-2">Text length</th>
            <th className="px-3 py-2">Updated</th>
          </tr>
        </thead>
        <tbody>
          {tasks.map((task) => (
            <tr key={task.id}>
              <td className={tableCell}>{task.dealer_name}</td>
              <td className={tableCell}>{task.channel_type}</td>
              <td className={tableCell}>{task.topic_title}</td>
              <td className={tableCell}>
                <span className="rounded bg-slate-100 px-2 py-1 text-xs font-medium text-slate-700">
                  {task.status}
                </span>
              </td>
              <td className={tableCell}>{`${task.provider_code ?? "-"} / ${task.model_code ?? "-"}`}</td>
              <td className={tableCell}>{task.current_text?.length ?? 0}</td>
              <td className={tableCell}>{new Date(task.updated_at).toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
