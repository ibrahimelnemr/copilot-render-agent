import "./globals.css";

export const metadata = {
  title: "APP_NAME",
  description: "APP_DESCRIPTION",
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
