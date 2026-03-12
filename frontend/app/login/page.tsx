"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { api, setToken } from "@/lib/api";
import { Button, Card, CardContent, CardHeader, Input, Label } from "@/components/ui";

export default function LoginPage() {
  const r = useRouter();
  const [email, setEmail] = useState("admin@hotelbi.local");
  const [password, setPassword] = useState("admin123!");
  const [error, setError] = useState<string | null>(null);

  return (
    <div className="min-h-screen flex items-center justify-center p-6">
      <Card className="w-full max-w-md">
        <CardHeader>
          <div className="text-lg font-semibold">Sign in</div>
          <div className="text-sm text-zinc-400">Hotel BI</div>
        </CardHeader>
        <CardContent className="space-y-3">
          <div className="space-y-1">
            <Label>Email</Label>
            <Input value={email} onChange={(e) => setEmail(e.target.value)} />
          </div>
          <div className="space-y-1">
            <Label>Password</Label>
            <Input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
          </div>
          {error ? <div className="text-sm text-red-400">{error}</div> : null}
          <Button
            className="w-full"
            onClick={async () => {
              setError(null);
              try {
                const res = await api.login(email, password);
                setToken(res.access_token);
                r.push("/app/uploads");
              } catch {
                setError("Login failed");
              }
            }}
          >
            Login
          </Button>
        </CardContent>
      </Card>
    </div>
  );
}
