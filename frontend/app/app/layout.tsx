"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { ReactNode, useEffect, useState } from "react";
import { api, clearToken, getToken } from "@/lib/api";
import { Button, cn } from "@/components/ui";

const nav = [
  { href: "/app/uploads", label: "Uploads" },
  { href: "/app/datasets", label: "Datasets" },
  { href: "/app/reports", label: "Report Builder" }
];

export default function AppLayout({ children }: { children: ReactNode }) {
  const p = usePathname();
  const [me, setMe] = useState<any | null>(null);

  useEffect(() => {
    const t = getToken();
    if (!t) location.href = "/login";
    api.me().then(setMe).catch(() => { clearToken(); location.href = "/login"; });
  }, []);

  return (
    <div className="mx-auto max-w-7xl p-6 space-y-4">
      <div className="flex items-center justify-between">
        <div>
          <div className="text-xl font-semibold">Hotel BI</div>
          <div className="text-sm text-zinc-400">{me ? `${me.email} • ${me.role?.name}` : ""}</div>
        </div>
        <Button variant="ghost" onClick={() => { clearToken(); location.href = "/login"; }}>Logout</Button>
      </div>

      <div className="grid grid-cols-12 gap-4">
        <aside className="col-span-12 md:col-span-3 lg:col-span-2">
          <div className="rounded-2xl border border-zinc-800 bg-zinc-900/40 p-2">
            {nav.map((i) => (
              <Link
                key={i.href}
                href={i.href}
                className={cn(
                  "block rounded-xl px-3 py-2 text-sm text-zinc-300 hover:bg-zinc-900",
                  p === i.href ? "bg-zinc-900 text-zinc-100" : ""
                )}
              >
                {i.label}
              </Link>
            ))}
          </div>
        </aside>
        <main className="col-span-12 md:col-span-9 lg:col-span-10">{children}</main>
      </div>
    </div>
  );
}
