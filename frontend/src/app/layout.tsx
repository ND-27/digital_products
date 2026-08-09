import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "دیجی‌فایل | محصولات دیجیتال",
  description: "دسترسی آسان به محصولات دیجیتال و اشتراک‌ها.",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="fa" dir="rtl">
      <body>{children}</body>
    </html>
  );
}
