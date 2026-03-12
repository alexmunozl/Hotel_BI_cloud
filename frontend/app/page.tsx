"use client";

import Link from "next/link";
import { Button, Card, CardContent, CardHeader } from "@/components/ui";

export default function HomePage() {
  return (
    <div className="min-h-screen">
      <div className="mx-auto max-w-5xl p-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-2xl font-semibold tracking-tight">Hotel BI</h1>
            <p className="text-zinc-400 mt-1">Upload CSV → Auto dataset → Build reports</p>
          </div>
          <Link href="/login"><Button>Login</Button></Link>
        </div>

        <div className="grid md:grid-cols-3 gap-4 mt-6">
          <Card>
            <CardHeader>
              <div className="font-medium">Ingestion</div>
              <div className="text-sm text-zinc-400">CSV → JSONB staging</div>
            </CardHeader>
            <CardContent className="text-sm text-zinc-300">
              Upload Opera exports; datasets and fields are created automatically.
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <div className="font-medium">Report Builder</div>
              <div className="text-sm text-zinc-400">Dimensions • Measures • Filters</div>
            </CardHeader>
            <CardContent className="text-sm text-zinc-300">
              Preview grouped results safely.
            </CardContent>
          </Card>
          <Card>
            <CardHeader>
              <div className="font-medium">Dashboards</div>
              <div className="text-sm text-zinc-400">Next</div>
            </CardHeader>
            <CardContent className="text-sm text-zinc-300">
              Pace, pickup, segmentation, forecast.
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  );
}
