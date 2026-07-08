import React from 'react'
import { cn } from '@/lib/utils'

interface LoadingSkeletonProps {
  className?: string
  variant?: 'text' | 'circular' | 'rectangular'
}

export const LoadingSkeleton = ({ className, variant = 'rectangular' }: LoadingSkeletonProps) => {
  const variantClasses = {
    text: 'h-4 rounded',
    circular: 'rounded-full',
    rectangular: 'rounded-lg',
  }

  return (
    <div
      className={cn(
        'animate-pulse bg-gray-200',
        variantClasses[variant],
        className
      )}
    />
  )
}

export const ProductCardSkeleton = () => {
  return (
    <div className="rounded-xl border border-gray-200 bg-white p-4 shadow-sm">
      <LoadingSkeleton className="w-full h-48 mb-4" variant="rectangular" />
      <LoadingSkeleton className="w-3/4 h-5 mb-2" variant="text" />
      <LoadingSkeleton className="w-1/2 h-4 mb-3" variant="text" />
      <div className="flex items-center gap-2 mb-3">
        <LoadingSkeleton className="w-8 h-8 rounded-full" variant="circular" />
        <LoadingSkeleton className="w-20 h-4" variant="text" />
      </div>
      <div className="flex items-center justify-between">
        <LoadingSkeleton className="w-16 h-6" variant="text" />
        <LoadingSkeleton className="w-24 h-10" variant="rectangular" />
      </div>
    </div>
  )
}
