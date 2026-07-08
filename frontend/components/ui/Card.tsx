import React from 'react'
import { cn } from '@/lib/utils'

interface CardProps {
  children: React.ReactNode
  className?: string
  hover?: boolean
}

export const Card = ({ children, className, hover = false }: CardProps) => {
  return (
    <div
      className={cn(
        'rounded-xl border border-gray-200 bg-white shadow-sm',
        hover && 'transition-all duration-200 hover:shadow-md hover:border-gray-300',
        className
      )}
    >
      {children}
    </div>
  )
}

export const CardHeader = ({ children, className }: { children: React.ReactNode; className?: string }) => {
  return (
    <div className={cn('p-6 border-b border-gray-100', className)}>
      {children}
    </div>
  )
}

export const CardContent = ({ children, className }: { children: React.ReactNode; className?: string }) => {
  return (
    <div className={cn('p-6', className)}>
      {children}
    </div>
  )
}

export const CardFooter = ({ children, className }: { children: React.ReactNode; className?: string }) => {
  return (
    <div className={cn('p-6 border-t border-gray-100', className)}>
      {children}
    </div>
  )
}
