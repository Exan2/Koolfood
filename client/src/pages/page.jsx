"use client"

import { useState, useRef, useEffect } from "react"
import { Button } from "@/components/ui/button"
import { Card, CardContent } from "@/components/ui/card"
import { Input } from "@/components/ui/input"
import { Utensils, Send, ArrowLeft } from "lucide-react"
import { Link } from "react-router-dom";
import axios from 'axios';
import { useAuth } from '../context/AuthContext';

export default function ChatPage() {
  const { currentUser, logout } = useAuth();
  const [messages, setMessages] = useState([
    {
      id: "1",
      type: "bot",
      content: `👋 Hello${currentUser ? ' ' + currentUser.username : ''}! I'm Chef Koolfood. How can I help you today? You can ask about our menu, place an order, or get cooking tips!`,
      timestamp: new Date(),
    },
  ]);
  const [inputValue, setInputValue] = useState("")
  const [isTyping, setIsTyping] = useState(false)
  const messagesEndRef = useRef(null)

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const addMessage = (message) => {
    const newMessage = {
      ...message,
      id: Date.now().toString(),
      timestamp: new Date(),
    }
    setMessages((prev) => [...prev, newMessage])
  }

  const sendToDialogflow = async (message) => {
    try {
      const token = localStorage.getItem('token');
      const response = await axios.post('http://localhost:8000/dialogflow', {
        message: message,
        sessionId: currentUser ? `user-${currentUser.id}` : 'guest-session'
      }, {
        headers: { 
          Authorization: `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      });
      return response.data;
    } catch (error) {
      console.error('Error sending message to Dialogflow:', error);
      return {
        response: "Sorry, I'm having trouble connecting to the server.",
        order_created: false
      };
    }
  }

  const handleSendMessage = async () => {
    if (!inputValue.trim()) return

    // Add user message to UI immediately
    addMessage({
      type: "user",
      content: inputValue,
    });

    const userMessage = inputValue;
    setInputValue("");

    setIsTyping(true);

    try {
      // Send to Dialogflow via backend
      const result = await sendToDialogflow(userMessage);
      
      // Add bot response to UI
      addMessage({
        type: "bot",
        content: result.response,
      });

      // Handle order creation
      if (result.order_created) {
        addMessage({
          type: "bot",
          content: `✅ Your order has been placed! Order ID: ${result.order_id}`,
        });
      }
    } catch (error) {
      console.error('Error:', error);
      addMessage({
        type: "bot",
        content: "Sorry, something went wrong. Please try again.",
      });
    } finally {
      setIsTyping(false);
    }
  }

  const handleOptionClick = (option) => {
    // Set the option as input and send immediately
    setInputValue(option);
    setTimeout(() => {
      handleSendMessage();
    }, 100);
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-orange-50 via-white to-red-50">
      {/* Enhanced Header */}
      <div
        className="bg-white/80 backdrop-blur-md border-b border-orange-200 p-4 shadow-lg"
        style={{
          boxShadow: "0 8px 25px -8px rgba(251, 146, 60, 0.2), inset 0 1px 0 rgba(255, 255, 255, 0.8)",
        }}
      >
        <div className="flex items-center justify-between max-w-4xl mx-auto">
          <div className="flex items-center space-x-4">
            <Link to="/">
              <Button
                variant="ghost"
                size="sm"
                className="text-gray-600 hover:bg-orange-50 shadow-sm hover:shadow-md transition-all duration-200 hover:scale-105"
                style={{
                  transform: "perspective(500px) rotateX(2deg)",
                  boxShadow: "0 4px 12px -4px rgba(251, 146, 60, 0.2)",
                }}
              >
                <ArrowLeft className="w-4 h-4 mr-2" />
                Back
              </Button>
            </Link>
            <div className="flex items-center space-x-3">
              <div
                className="w-10 h-10 bg-gradient-to-r from-orange-500 to-red-500 rounded-xl flex items-center justify-center shadow-lg"
                style={{
                  transform: "perspective(500px) rotateY(15deg)",
                  boxShadow: "0 8px 25px -8px rgba(251, 146, 60, 0.4)",
                }}
              >
                <Utensils className="w-5 h-5 text-white" />
              </div>
              <div>
                <h1 className="font-semibold text-gray-800">Chef Koolfood</h1>
                <p className="text-sm text-green-600">Online</p>
              </div>
            </div>
          </div>
          {currentUser && (
            <div className="flex items-center space-x-2">
              <span className="text-gray-600">Hi, {currentUser.username}</span>
              <Button
                variant="outline"
                size="sm"
                onClick={logout}
                className="text-gray-600 hover:bg-orange-50"
              >
                Logout
              </Button>
            </div>
          )}
        </div>
      </div>

      {/* Enhanced Chat Messages */}
      <div className="max-w-4xl mx-auto p-4 pb-24">
        <div className="space-y-6">
          {messages.map((message) => (
            <div key={message.id} className={`flex ${message.type === "user" ? "justify-end" : "justify-start"}`}>
              <div className={`max-w-xs lg:max-w-md ${message.type === "user" ? "order-2" : "order-1"}`}>
                {message.type === "bot" && (
                  <div className="flex items-center space-x-2 mb-2">
                    <div
                      className="w-8 h-8 bg-gradient-to-r from-orange-500 to-red-500 rounded-full flex items-center justify-center shadow-lg"
                      style={{
                        transform: "perspective(500px) rotateY(10deg)",
                        boxShadow: "0 4px 12px -4px rgba(251, 146, 60, 0.4)",
                      }}
                    >
                      <Utensils className="w-4 h-4 text-white" />
                    </div>
                    <span className="text-sm text-gray-600">Chef Koolfood</span>
                  </div>
                )}

                <Card
                  className={`${
                    message.type === "user"
                      ? "bg-gradient-to-r from-orange-500 to-red-500 text-white border-0"
                      : "bg-white/80 backdrop-blur-sm border-orange-200"
                  } shadow-lg hover:shadow-xl transition-all duration-300`}
                  style={{
                    transform: "perspective(1000px) rotateX(2deg)",
                    boxShadow:
                      message.type === "user"
                        ? "0 8px 25px -8px rgba(251, 146, 60, 0.4), inset 0 1px 0 rgba(255, 255, 255, 0.2)"
                        : "0 8px 25px -8px rgba(0, 0, 0, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.8)",
                  }}
                >
                  <CardContent className="p-4">
                    <p className="text-sm whitespace-pre-line">{message.content}</p>
                  </CardContent>
                </Card>

                <p className="text-xs text-gray-500 mt-1 px-2">
                  {message.timestamp.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}
                </p>
              </div>
            </div>
          ))}

          {isTyping && (
            <div className="flex justify-start">
              <div className="max-w-xs lg:max-w-md">
                <div className="flex items-center space-x-2 mb-2">
                  <div
                    className="w-8 h-8 bg-gradient-to-r from-orange-500 to-red-500 rounded-full flex items-center justify-center shadow-lg"
                    style={{
                      transform: "perspective(500px) rotateY(10deg)",
                      boxShadow: "0 4px 12px -4px rgba(251, 146, 60, 0.4)",
                    }}
                  >
                    <Utensils className="w-4 h-4 text-white" />
                  </div>
                  <span className="text-sm text-gray-600">Chef Koolfood</span>
                </div>
                <Card
                  className="bg-white/80 backdrop-blur-sm border-orange-200 shadow-lg"
                  style={{
                    transform: "perspective(1000px) rotateX(2deg)",
                    boxShadow: "0 8px 25px -8px rgba(0, 0, 0, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.8)",
                  }}
                >
                  <CardContent className="p-4">
                    <div className="flex space-x-1">
                      <div className="w-2 h-2 bg-orange-400 rounded-full animate-bounce"></div>
                      <div
                        className="w-2 h-2 bg-orange-400 rounded-full animate-bounce"
                        style={{ animationDelay: "0.1s" }}
                      ></div>
                      <div
                        className="w-2 h-2 bg-orange-400 rounded-full animate-bounce"
                        style={{ animationDelay: "0.2s" }}
                      ></div>
                    </div>
                  </CardContent>
                </Card>
              </div>
            </div>
          )}

          <div ref={messagesEndRef} />
        </div>
      </div>

      {/* Enhanced Input Area */}
      <div
        className="fixed bottom-0 left-0 right-0 bg-white/80 backdrop-blur-md border-t border-orange-200 p-4 shadow-2xl"
        style={{
          boxShadow: "0 -8px 25px -8px rgba(251, 146, 60, 0.2), inset 0 1px 0 rgba(255, 255, 255, 0.8)",
        }}
      >
        <div className="max-w-4xl mx-auto">
          <div className="flex space-x-2">
            <Input
              value={inputValue}
              onChange={(e) => setInputValue(e.target.value)}
              placeholder="What would you like to order?"
              className="flex-1 border-orange-200 focus:border-orange-500 focus:ring-orange-500 rounded-xl shadow-sm backdrop-blur-sm bg-white/80"
              onKeyPress={(e) => e.key === "Enter" && handleSendMessage()}
              style={{
                boxShadow: "inset 0 2px 4px rgba(0, 0, 0, 0.05), 0 1px 2px rgba(0, 0, 0, 0.05)",
              }}
            />
            <Button
              onClick={handleSendMessage}
              disabled={!inputValue.trim() || isTyping}
              className="bg-gradient-to-r from-orange-500 to-red-500 hover:from-orange-600 hover:to-red-600 text-white rounded-xl shadow-lg hover:shadow-xl transition-all duration-300 hover:scale-105"
              style={{
                transform: "perspective(500px) rotateX(5deg)",
                boxShadow: "0 8px 25px -8px rgba(251, 146, 60, 0.4)",
              }}
            >
              <Send className="w-4 h-4" />
            </Button>
          </div>
        </div>
      </div>
    </div>
  );
}