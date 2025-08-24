"use client"

import { useState, useEffect } from "react"
import { Button } from "@/components/ui/button"
import { ArrowRight, Coffee, Utensils, Heart } from "lucide-react"
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from '../context/AuthContext';

export default function HomePage() {
  const [mousePosition, setMousePosition] = useState({ x: 50, y: 50 })
  const { currentUser } = useAuth();
  const navigate = useNavigate();

  useEffect(() => {
    const handleMouseMove = (e) => {
      setMousePosition({
        x: (e.clientX / window.innerWidth) * 100,
        y: (e.clientY / window.innerHeight) * 100,
      })
    }

    window.addEventListener("mousemove", handleMouseMove)
    return () => window.removeEventListener("mousemove", handleMouseMove)
  }, [])

  return (
    <div className="h-screen w-screen overflow-hidden relative bg-gradient-to-br from-orange-50 via-white to-red-50">
      {/* Food-themed Background */}
      <div className="absolute inset-0">
        {/* Dynamic gradient background */}
        <div
          className="absolute inset-0 opacity-40"
          style={{
            background: `radial-gradient(circle at ${mousePosition.x}% ${mousePosition.y}%, 
              rgba(251, 146, 60, 0.15) 0%, 
              rgba(239, 68, 68, 0.1) 25%, 
              rgba(245, 158, 11, 0.08) 50%, 
              rgba(255, 255, 255, 0.9) 100%)`,
          }}
        />

        {/* 3D floating food elements */}
        <div
          className="absolute top-20 left-20 w-80 h-80 bg-gradient-to-r from-orange-200/30 to-red-200/30 rounded-full blur-3xl animate-pulse"
          style={{
            transform: "perspective(1000px) rotateX(45deg)",
            boxShadow: "0 25px 50px -12px rgba(251, 146, 60, 0.25)",
          }}
        />
        <div
          className="absolute bottom-20 right-20 w-64 h-64 bg-gradient-to-r from-red-200/30 to-yellow-200/30 rounded-full blur-3xl animate-pulse delay-1000"
          style={{
            transform: "perspective(1000px) rotateY(45deg)",
            boxShadow: "0 25px 50px -12px rgba(239, 68, 68, 0.25)",
          }}
        />

        {/* Food pattern grid */}
        <div
          className="absolute inset-0 opacity-5"
          style={{
            backgroundImage: `
              linear-gradient(rgba(251, 146, 60, 0.3) 1px, transparent 1px),
              linear-gradient(90deg, rgba(251, 146, 60, 0.3) 1px, transparent 1px)
            `,
            backgroundSize: "60px 60px",
            transform: "perspective(1000px) rotateX(60deg) scale(2)",
            transformOrigin: "center bottom",
          }}
        />
      </div>

      {/* Navigation with food-styled logo */}
      <nav className="relative z-50 p-8">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-2">
            {/* Food-styled text logo */}
            <h1
              className="text-4xl font-black bg-gradient-to-r from-orange-600 via-red-500 to-yellow-500 bg-clip-text text-transparent relative"
              style={{
                textShadow: "0 4px 8px rgba(251, 146, 60, 0.3)",
                transform: "perspective(1000px) rotateX(10deg)",
                fontFamily: "serif",
              }}
            >
              K🍕🍔l
              <span className="text-red-500">f</span>
              <span className="text-orange-500">🍟</span>
              <span className="text-yellow-500">🍰</span>d{/* Food decorations around logo */}
              <span className="absolute -top-2 -right-2 text-lg animate-bounce">🍕</span>
              <span className="absolute -bottom-1 -left-1 text-sm animate-pulse">🍔</span>
            </h1>
          </div>

          <div className="flex items-center space-x-6">
            {currentUser ? (
              <Button
                onClick={() => navigate('/chat')}
                variant="outline"
                className="relative group border-orange-200 text-orange-700 hover:bg-orange-50 px-8 py-3 rounded-xl shadow-lg hover:shadow-xl transition-all duration-300 hover:scale-105 bg-transparent"
                style={{
                  transform: "perspective(1000px) rotateX(5deg)",
                  boxShadow: "0 8px 25px -8px rgba(0, 0, 0, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.6)",
                }}
              >
                <span className="relative">Go to Chat</span>
              </Button>
            ) : (
              <Link to="/login">
                <Button
                  variant="outline"
                  className="relative group border-orange-200 text-orange-700 hover:bg-orange-50 px-8 py-3 rounded-xl shadow-lg hover:shadow-xl transition-all duration-300 hover:scale-105 bg-transparent"
                  style={{
                    transform: "perspective(1000px) rotateX(5deg)",
                    boxShadow: "0 8px 25px -8px rgba(0, 0, 0, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.6)",
                  }}
                >
                  <span className="relative">Login</span>
                </Button>
              </Link>
            )}
          </div>
        </div>
      </nav>

      {/* Main Content with food theme */}
      <div className="relative z-40 flex items-center justify-center h-full -mt-20">
        <div className="text-center max-w-4xl mx-auto px-8">
          {/* Food-themed main heading */}
          <div className="relative mb-8">
            <h2
              className="text-7xl font-black mb-6 leading-tight text-gray-800"
              style={{
                textShadow: "0 8px 16px rgba(0,0,0,0.1), 0 4px 8px rgba(251, 146, 60, 0.2)",
                transform: "perspective(1000px) rotateX(15deg)",
              }}
            >
              Delicious
              <br />
              <span
                className="bg-gradient-to-r from-orange-600 via-red-500 to-yellow-500 bg-clip-text text-transparent"
                style={{
                  textShadow: "0 0 30px rgba(251, 146, 60, 0.5)",
                }}
              >
                Food Ordering
              </span>
            </h2>

            {/* Floating food emojis around text */}
            <div className="absolute -top-8 -left-8 text-4xl animate-bounce opacity-60">🍕</div>
            <div className="absolute -top-4 -right-6 text-3xl animate-bounce delay-300 opacity-60">🍔</div>
            <div className="absolute -bottom-6 left-16 text-3xl animate-bounce delay-500 opacity-60">🍰</div>
            <div className="absolute -bottom-4 right-12 text-2xl animate-bounce delay-700 opacity-60">🍟</div>
            <div className="absolute top-1/2 -left-12 text-2xl animate-bounce delay-1000 opacity-60">🥗</div>
            <div className="absolute top-1/2 -right-10 text-2xl animate-bounce delay-1200 opacity-60">🍜</div>
          </div>

          {/* Food-focused slogan */}
          <p
            className="text-xl text-gray-600 mb-12 font-light"
            style={{
              textShadow: "0 2px 4px rgba(0,0,0,0.05)",
              transform: "perspective(1000px) rotateX(5deg)",
            }}
          >
            Order food effortlessly with our AI-powered chatbot
          </p>

          {/* Food-themed action button */}
          <div className="relative inline-block">
            <Button
              onClick={() => currentUser ? navigate('/chat') : navigate('/login')}
              className="relative group bg-gradient-to-r from-orange-500 via-red-500 to-yellow-500 hover:from-orange-600 hover:via-red-600 hover:to-yellow-600 text-white text-xl font-semibold px-12 py-6 rounded-2xl shadow-2xl transition-all duration-500 hover:scale-110 border-0"
              style={{
                transform: "perspective(1000px) rotateX(10deg) rotateY(-2deg)",
                boxShadow:
                  "0 25px 50px -12px rgba(251, 146, 60, 0.4), 0 0 0 1px rgba(255, 255, 255, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.2)",
              }}
            >
              <div className="absolute inset-0 bg-gradient-to-r from-white/20 to-transparent rounded-2xl opacity-0 group-hover:opacity-100 transition-opacity duration-300" />
              <div className="relative flex items-center space-x-3">
                <Utensils className="w-6 h-6" />
                <span>Order Now</span>
                <ArrowRight className="w-6 h-6 group-hover:translate-x-2 transition-transform duration-300" />
              </div>

              {/* Enhanced button glow */}
              <div className="absolute -inset-2 bg-gradient-to-r from-orange-500 to-red-500 rounded-2xl blur-xl opacity-30 group-hover:opacity-60 transition-opacity duration-300 -z-10" />
            </Button>

            {/* Food-themed sparkle effects */}
            <Coffee
              className="absolute -top-4 -right-4 w-8 h-8 text-orange-400 animate-spin opacity-70"
              style={{ transform: "perspective(500px) rotateX(45deg)" }}
            />
            <Heart
              className="absolute -bottom-4 -left-4 w-6 h-6 text-red-400 animate-pulse opacity-70"
              style={{ transform: "perspective(500px) rotateY(45deg)" }}
            />
          </div>

          {/* Food-themed floating feature cards */}
          <div className="absolute top-1/2 left-16 transform -translate-y-1/2">
            <div
              className="w-72 h-44 bg-white/80 backdrop-blur-xl rounded-3xl p-6 shadow-2xl border border-orange-100/40 hover:scale-105 transition-transform duration-300"
              style={{
                transform: "perspective(1000px) rotateY(15deg) rotateX(5deg)",
                boxShadow: "0 25px 50px -12px rgba(251, 146, 60, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.6)",
              }}
            >
              <div className="text-4xl mb-4">🍳</div>
              <h3 className="text-gray-800 font-semibold mb-2">ORDER FOOD</h3>
              <p className="text-gray-600 text-sm">Place your order through our chatbot</p>
            </div>
          </div>

          <div className="absolute top-1/2 right-16 transform -translate-y-1/2 mt-20">
            <div
              className="w-72 h-44 bg-white/80 backdrop-blur-xl rounded-3xl p-6 shadow-2xl border border-red-100/40 hover:scale-105 transition-transform duration-300"
              style={{
                transform: "perspective(1000px) rotateY(-15deg) rotateX(5deg)",
                boxShadow: "0 25px 50px -12px rgba(239, 68, 68, 0.3), inset 0 1px 0 rgba(255, 255, 255, 0.6)",
              }}
            >
              <div className="text-4xl mb-4">🥘</div>
              <h3 className="text-gray-800 font-semibold mb-2">TRACK ORDER</h3>
              <p className="text-gray-600 text-sm">Track your order in real-time</p>
            </div>
          </div>
        </div>
      </div>

      {/* Floating food particles with 3D effect */}
      <div className="absolute inset-0 pointer-events-none">
        {[...Array(12)].map((_, i) => {
          const foodEmojis = ["🍕", "🍔", "🍟", "🍰", "🥗", "🍜", "🍳", "🥘", "🍝", "🥩", "🍞", "🧀"]
          const randomEmoji = foodEmojis[Math.floor(Math.random() * foodEmojis.length)]
          return (
            <div
              key={i}
              className="absolute text-2xl opacity-10"
              style={{
                left: `${Math.random() * 100}%`,
                top: `${Math.random() * 100}%`,
                animation: `float3d ${3 + Math.random() * 4}s ease-in-out infinite`,
                animationDelay: `${Math.random() * 2}s`,
                transform: `perspective(1000px) rotateX(${Math.random() * 360}deg) rotateY(${Math.random() * 360}deg)`,
              }}
            >
              {randomEmoji}
            </div>
          )
        })}
      </div>

      <style>{`
        @keyframes float3d {
          0%, 100% { 
            transform: perspective(1000px) translateY(0px) rotateX(0deg) rotateY(0deg) rotateZ(0deg); 
            opacity: 0.1; 
          }
          50% { 
            transform: perspective(1000px) translateY(-30px) rotateX(180deg) rotateY(180deg) rotateZ(180deg); 
            opacity: 0.3; 
          }
        }
      `}</style>
    </div>
  );
}