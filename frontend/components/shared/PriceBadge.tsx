import React from 'react'
import { cn } from '@/lib/utils'

interface PriceBadgeProps {
  price: number
  originalPrice?: number
  className?: string
  size?: 'sm' | 'md' | 'lg'
}

export const PriceBadge = ({ price, originalPrice, className, size = 'md' }: PriceBadgeProps) => {
  const sizeClasses = {
    sm: 'text-sm',
    md: 'text-base',
    lg: 'text-lg',
  }

  const hasDiscount = originalPrice && originalPrice > price

  return (
    <div className={cn('flex items-center gap-2', className)}>
      <span className={cn('font-bold text-gray-900', sizeClasses[size])}>
        ${price.toFixed(2)}
      </span>
      {hasDiscount && (
        <span className={cn('text-gray-400 line-through', sizeClasses[size])}>
          ${originalPrice?.toFixed(2)}
        </span>
      )}
    </div>
  )
}
