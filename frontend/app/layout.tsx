import type { Metadata } from "next";
import "./styles.css";

export const metadata: Metadata = {
  title: "Dealer Content Operations",
  description: "Tasks table for content operations",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body className="bg-slate-100">{children}</body>
    </html>
  );
}
