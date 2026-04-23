"use client"

import React, { useState, useRef, useEffect } from 'react'
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from "./ui/card"
import { Button } from "./ui/button"
import { Input } from "./ui/input"
import { Send, Sparkles, User } from "lucide-react"

interface Message {
  role: 'aura' | 'user'
  content: string
}

export function ChatBox() {
  const [messages, setMessages] = useState<Message[]>([
    { role: 'aura', content: "Hello! I'm Aura. I've analyzed your POS data and local weather patterns. How can I help you optimize your sales today?" }
  ])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const scrollRef = useRef<HTMLDivElement>(null)

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    if (scrollRef.current) {
      scrollRef.current.scrollTop = scrollRef.current.scrollHeight
    }
  }, [messages, isLoading])

  const handleSend = async () => {
    if (!input.trim()) return

    const userMessage = input
    setInput('')
    setMessages(prev => [...prev, { role: 'user', content: userMessage }])
    setIsLoading(true)

    // Simulate AI Thinking (We will wire this to your FastAPI /ai/chat route next)
    setTimeout(() => {
      setMessages(prev => [...prev, { 
        role: 'aura', 
        content: `I noticed that when it rains on Tuesday mornings, your latte sales drop by 15%, but your delivery orders for pastries increase. Would you like me to create a 'Rainy Day' promotion for your delivery app?` 
      }])
      setIsLoading(false)
    }, 1500)
  }

  return (
    <Card className="col-span-3 flex flex-col h-[550px] shadow-xl border-slate-200 overflow-hidden">
      <CardHeader className="bg-slate-900 text-white p-4">
        <div className="flex items-center gap-2">
          <div className="bg-blue-500 p-1.5 rounded-lg">
            <Sparkles className="h-4 w-4 text-white" />
          </div>
          <div>
            <CardTitle className="text-sm font-bold">Aura Intelligence</CardTitle>
            <CardDescription className="text-[10px] text-slate-400 uppercase tracking-widest">Advanced RAG Engine</CardDescription>
          </div>
        </div>
      </CardHeader>

      <CardContent className="flex-1 overflow-y-auto p-4 space-y-4 bg-slate-50/50" ref={scrollRef}>
        {messages.map((m, i) => (
          <div key={i} className={`flex ${m.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`max-w-[85%] p-3 rounded-2xl text-sm shadow-sm ${
              m.role === 'user' 
                ? 'bg-blue-600 text-white rounded-tr-none' 
                : 'bg-white text-slate-700 border border-slate-200 rounded-tl-none'
            }`}>
              {m.content}
            </div>
          </div>
        ))}
        {isLoading && (
          <div className="flex justify-start">
            <div className="bg-white border border-slate-200 p-3 rounded-2xl rounded-tl-none flex gap-1">
              <span className="w-1.5 h-1.5 bg-slate-300 rounded-full animate-bounce"></span>
              <span className="w-1.5 h-1.5 bg-slate-300 rounded-full animate-bounce [animation-delay:0.2s]"></span>
              <span className="w-1.5 h-1.5 bg-slate-300 rounded-full animate-bounce [animation-delay:0.4s]"></span>
            </div>
          </div>
        )}
      </CardContent>

      <div className="p-4 bg-white border-t border-slate-100 flex gap-2">
        <Input 
          placeholder="Ask about Sunday sales..." 
          value={input}
          onChange={(e) => setInput(e.target.value)}
          onKeyDown={(e) => e.key === 'Enter' && handleSend()}
          className="bg-slate-50 border-none focus-visible:ring-1 focus-visible:ring-blue-500"
        />
        <Button size="icon" onClick={handleSend} className="bg-blue-600 hover:bg-blue-700 shrink-0">
          <Send className="h-4 w-4" />
        </Button>
      </div>
    </Card>
  )
}