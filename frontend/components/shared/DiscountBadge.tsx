import React from 'react'
import { cn } from '@/lib/utils'

interface DiscountBadgeProps {
  discount: number
  className?: string
  size?: 'sm' | 'md' | 'lg'
}

export const DiscountBadge = ({ discount, className, size = 'md' }: DiscountBadgeProps) => {
  const sizeClasses = {
    sm: 'text-xs px-2 py-0.5',
    md: 'text-sm px-2.5 py-1',
    lg: 'text-base px-3 py-1.5',
  }

  return (
    <span
      className={cn(
        'inline-flex items-center justify-center rounded-full font-semibold bg-green-100 text-green-700',
        sizeClasses[size],
        className
      )}
    >
      -{discount}%
    </span>
  )
}
