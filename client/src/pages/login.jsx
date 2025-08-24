"use client"
import React from "react"
import { useState } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Label } from "@/components/ui/label"
import { Mail, Lock, ArrowLeft, Utensils, User } from "lucide-react"
import { Link, useNavigate } from "react-router-dom"
import { useAuth } from '../context/AuthContext';

export default function LoginPage() {
  const [isLogin, setIsLogin] = useState(true)
  const [username, setUsername] = useState("")
  const [email, setEmail] = useState("")
  const [password, setPassword] = useState("")
  const [error, setError] = useState("")
  const [loading, setLoading] = useState(false)
  const { register, login } = useAuth()
  const navigate = useNavigate() 

  const handleSubmit = async (e) => {
    e.preventDefault()
    setError("")
    setLoading(true)
    
    try {
      if (isLogin) {
        await login(username, password)
        navigate('/chat')
      } else {
        await register(username, email, password)
        setError("Registration successful! Please login.")
        setIsLogin(true)
      }
    } catch (err) {
      setError(err)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50 via-white to-red-50 flex items-center justify-center p-4">
      {/* Enhanced Back Button */}
      <Link to="/" className="absolute top-8 left-8 z-50">
        <Button
          variant="ghost"
          className="text-gray-600 hover:bg-orange-50 backdrop-blur-sm rounded-xl px-6 py-3 shadow-lg hover:shadow-xl transition-all duration-300 hover:scale-105"
          style={{
            transform: "perspective(1000px) rotateX(5deg)",
            boxShadow: "0 8px 25px -8px rgba(0, 0, 0, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.6)",
          }}
        >
          <ArrowLeft className="w-5 h-5 mr-2" />
          Back to Home
        </Button>
      </Link>

      {/* Food-styled Logo */}
      <div className="text-center mb-8 absolute top-8">
        <h1
          className="text-4xl font-black bg-gradient-to-r from-orange-600 via-red-500 to-yellow-500 bg-clip-text text-transparent mb-4 relative"
          style={{
            textShadow: "0 4px 8px rgba(251, 146, 60, 0.3)",
            transform: "perspective(1000px) rotateX(10deg)",
            fontFamily: "serif",
          }}
        >
          K🍕🍔l
          <span className="text-red-500">f</span>
          <span className="text-orange-500">🍟</span>
          <span className="text-yellow-500">🍰</span>d
          <span className="absolute -top-2 -right-2 text-lg animate-bounce">🍕</span>
          <span className="absolute -bottom-1 -left-1 text-sm animate-pulse">🍔</span>
        </h1>
        <Utensils
          className="w-6 h-6 text-orange-400 mx-auto animate-pulse opacity-60"
          style={{ transform: "perspective(500px) rotateY(45deg)" }}
        />
      </div>

      {/* Enhanced Form Container */}
      <div
        className="bg-white/80 backdrop-blur-2xl rounded-3xl p-8 shadow-2xl border border-orange-100/50 w-full max-w-md"
        style={{
          transform: "perspective(1000px) rotateX(5deg)",
          boxShadow: "0 50px 100px -20px rgba(0, 0, 0, 0.15), inset 0 1px 0 rgba(255, 255, 255, 0.8)",
        }}
      >
        {/* Form Header */}
        <div className="text-center mb-8">
          <h2
            className="text-2xl font-bold text-gray-800 mb-2"
            style={{
              textShadow: "0 2px 4px rgba(0,0,0,0.05)",
            }}
          >
            {isLogin ? "Good to see you again!" : "Join Now"}
          </h2>
          <p className="text-gray-600">
            {isLogin ? "Login to place your order" : "Sign up to place your order"}
          </p>
        </div>

        {error && (
          <div className={`mb-4 p-3 rounded-lg text-center ${typeof error === 'string' && error.includes("successful") ? "bg-green-100 text-green-700" : "bg-red-100 text-red-700"}`}>
            {typeof error === 'string' ? error : 'An error occurred'}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-6">
          {!isLogin && (
            <div className="space-y-2">
              <Label htmlFor="username" className="text-gray-700 font-medium">
                Username
              </Label>
              <div className="relative">
                <User className="absolute left-4 top-1/2 transform -translate-y-1/2 text-orange-400 h-5 w-5" />
                <Input
                  id="username"
                  type="text"
                  placeholder="Enter your username"
                  value={username}
                  onChange={(e) => setUsername(e.target.value)}
                  required
                  className="pl-12 border-orange-200 focus:border-orange-500 focus:ring-orange-500 rounded-xl h-12 shadow-sm backdrop-blur-sm bg-white/80"
                />
              </div>
            </div>
          )}

          <div className="space-y-2">
            <Label htmlFor={isLogin ? "username_email" : "email"} className="text-gray-700 font-medium">
              {isLogin ? "Username" : "Email Address"}
            </Label>
            <div className="relative">
              <Mail className="absolute left-4 top-1/2 transform -translate-y-1/2 text-orange-400 h-5 w-5" />
              <Input
                id={isLogin ? "username_email" : "email"}
                type={isLogin ? "text" : "email"}
                placeholder={isLogin ? "Enter your username" : "Enter your email"}
                value={isLogin ? username : email}
                onChange={(e) => isLogin ? setUsername(e.target.value) : setEmail(e.target.value)}
                required
                className="pl-12 border-orange-200 focus:border-orange-500 focus:ring-orange-500 rounded-xl h-12 shadow-sm backdrop-blur-sm bg-white/80"
              />
            </div>
          </div>

          <div className="space-y-2">
            <Label htmlFor="password" className="text-gray-700 font-medium">
              Password
            </Label>
            <div className="relative">
              <Lock className="absolute left-4 top-1/2 transform -translate-y-1/2 text-orange-400 h-5 w-5" />
              <Input
                id="password"
                type="password"
                placeholder="Enter your password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                minLength={6}
                className="pl-12 border-orange-200 focus:border-orange-500 focus:ring-orange-500 rounded-xl h-12 shadow-sm backdrop-blur-sm bg-white/80"
              />
            </div>
          </div>

          {isLogin && (
            <div className="flex items-center justify-between">
              <label className="flex items-center space-x-2">
                <input
                  type="checkbox"
                  className="rounded border-orange-300 text-orange-600 focus:ring-orange-500 shadow-sm"
                />
                <span className="text-gray-600 text-sm">Remember me</span>
              </label>
              <a href="#" className="text-orange-600 hover:text-orange-700 text-sm">
                Forgot password?
              </a>
            </div>
          )}

          {/* Enhanced Submit Button */}
          <Button
            type="submit"
            disabled={loading}
            className="w-full relative group bg-gradient-to-r from-orange-500 via-red-500 to-yellow-500 hover:from-orange-600 hover:via-red-600 hover:to-yellow-600 text-white font-semibold py-3 rounded-xl shadow-2xl transition-all duration-500 hover:scale-105 border-0"
            style={{
              boxShadow: "0 25px 50px -12px rgba(251, 146, 60, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.2)",
            }}
          >
            {loading ? (
              <span className="relative flex items-center justify-center">
                <svg className="animate-spin -ml-1 mr-3 h-5 w-5 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                  <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                  <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                Processing...
              </span>
            ) : (
              <span className="relative flex items-center justify-center">
                {isLogin ? "Login " : "Sign Up"}
                <Utensils className="w-5 h-5 ml-2 group-hover:rotate-180 transition-transform duration-500" />
              </span>
            )}
          </Button>
        </form>

        {/* Enhanced Social Login */}
        <div className="mt-6 space-y-3">
          <Button
            variant="outline"
            className="w-full border-orange-200 hover:bg-orange-50 rounded-xl py-3 shadow-sm hover:shadow-md transition-all duration-200 hover:scale-105 bg-transparent"
            style={{
              transform: "perspective(500px) rotateX(2deg)",
              boxShadow: "0 4px 12px -4px rgba(0, 0, 0, 0.1)",
            }}
          >
            <svg className="w-5 h-5 mr-2" viewBox="0 0 24 24">
              <path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/>
              <path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/>
              <path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/>
              <path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/>
            </svg>
            Continue with Google
          </Button>
        </div>

        {/* Toggle */}
        <div className="text-center mt-8">
          <p className="text-gray-600">
            {isLogin ? "New User?" : "Already have an account?"}
            <button
              onClick={() => {
                setIsLogin(!isLogin)
                setError("")
              }}
              className="ml-2 text-orange-600 hover:text-orange-700 font-medium transition-colors duration-300"
            >
              {isLogin ? "Join now" : "Sign in"}
            </button>
          </p>
        </div>

        {/* Decorative food elements */}
        <div className="absolute -top-4 -right-4 text-2xl animate-bounce opacity-40">🍕</div>
        <div className="absolute -bottom-4 -left-4 text-xl animate-pulse opacity-40">🍰</div>
      </div>
    </div>
  );
}