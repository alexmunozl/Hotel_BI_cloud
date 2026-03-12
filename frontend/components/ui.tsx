import { clsx } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: any[]) {
  return twMerge(clsx(inputs));
}

export function Card(props: React.HTMLAttributes<HTMLDivElement>) {
  return <div {...props} className={cn("rounded-2xl bg-zinc-900/60 border border-zinc-800 shadow-sm", props.className)} />;
}

export function CardHeader(props: React.HTMLAttributes<HTMLDivElement>) {
  return <div {...props} className={cn("p-4 border-b border-zinc-800", props.className)} />;
}

export function CardContent(props: React.HTMLAttributes<HTMLDivElement>) {
  return <div {...props} className={cn("p-4", props.className)} />;
}

export function Button(
  props: React.ButtonHTMLAttributes<HTMLButtonElement> & { variant?: "primary" | "secondary" | "ghost" }
) {
  const { variant = "primary", className, ...rest } = props;
  const base = "rounded-xl px-4 py-2 text-sm font-medium transition outline-none focus:ring-2 focus:ring-zinc-400/30";
  const styles =
    variant === "primary"
      ? "bg-zinc-100 text-zinc-950 hover:bg-zinc-200"
      : variant === "secondary"
        ? "bg-zinc-800 text-zinc-100 hover:bg-zinc-700 border border-zinc-700"
        : "bg-transparent text-zinc-100 hover:bg-zinc-900 border border-zinc-800";
  return <button {...rest} className={cn(base, styles, className)} />;
}

export function Input(props: React.InputHTMLAttributes<HTMLInputElement>) {
  return (
    <input
      {...props}
      className={cn(
        "w-full rounded-xl bg-zinc-950/40 border border-zinc-800 px-3 py-2 text-sm text-zinc-100 placeholder:text-zinc-500 focus:outline-none focus:ring-2 focus:ring-zinc-400/30",
        props.className
      )}
    />
  );
}

export function Label(props: React.LabelHTMLAttributes<HTMLLabelElement>) {
  return <label {...props} className={cn("text-sm text-zinc-300", props.className)} />;
}

export function Divider() {
  return <div className="h-px w-full bg-zinc-800" />;
}
