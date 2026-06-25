import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Dish Dashboard — Manage Your Menu",
  description:
    "A real-time dish management dashboard to manage and display dish information, toggle published status, and view live updates.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body>
        {/* Animated mesh gradient background */}
        <div className="bg-mesh" aria-hidden="true" />
        {children}
      </body>
    </html>
  );
}
