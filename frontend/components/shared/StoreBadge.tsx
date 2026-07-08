import React from 'react'
import { cn } from '@/lib/utils'

interface StoreBadgeProps {
  storeName: string
  storeLogo?: string
  className?: string
  size?: 'sm' | 'md' | 'lg'
}

export const StoreBadge = ({ storeName, storeLogo, className, size = 'md' }: StoreBadgeProps) => {
  const sizeClasses = {
    sm: 'text-xs px-2 py-1 gap-1.5',
    md: 'text-sm px-3 py-1.5 gap-2',
    lg: 'text-base px-4 py-2 gap-2.5',
  }

  const iconSizes = {
    sm: 'w-4 h-4',
    md: 'w-5 h-5',
    lg: 'w-6 h-6',
  }

  return (
    <div
      className={cn(
        'inline-flex items-center rounded-full border border-gray-200 bg-white text-gray-700',
        sizeClasses[size],
        className
      )}
    >
      {storeLogo ? (
        <img src={storeLogo} alt={storeName} className={cn('rounded-full object-cover', iconSizes[size])} />
      ) : (
        <div className={cn('rounded-full bg-gray-100', iconSizes[size])} />
      )}
      <span className="font-medium">{storeName}</span>
    </div>
  )
}
