import { useState } from 'react'
import { Routes, Route, Link } from "react-router-dom";
import HomePage from './pages/mainpage';
import LoginPage from './pages/login';
import ChatPage from './pages/page';
import { AuthProvider } from '@/context/AuthContext';

import './index.css' // Make sure this has @tailwind directives

export default function App() {
  return (
    <AuthProvider>
    <Routes>
      <Route path="/" element={<HomePage />} />
        <Route path="login" element={<LoginPage />} />
        <Route path="/chat" element={<ChatPage />} />
    </Routes>
    </AuthProvider>
  );
}   