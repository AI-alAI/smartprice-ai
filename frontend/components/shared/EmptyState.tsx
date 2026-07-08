import React from 'react'
import { Search, Heart, Bell, Package } from 'lucide-react'
import { Button } from '@/components/ui/Button'
import { cn } from '@/lib/utils'

interface EmptyStateProps {
  icon?: 'search' | 'heart' | 'bell' | 'package' | React.ReactNode
  title: string
  description?: string
  action?: {
    label: string
    onClick: () => void
  }
  className?: string
}

export const EmptyState = ({ icon, title, description, action, className }: EmptyStateProps) => {
  const icons = {
    search: <Search className="w-12 h-12 text-gray-300" />,
    heart: <Heart className="w-12 h-12 text-gray-300" />,
    bell: <Bell className="w-12 h-12 text-gray-300" />,
    package: <Package className="w-12 h-12 text-gray-300" />,
  }

  return (
    <div className={cn('flex flex-col items-center justify-center py-12 text-center', className)}>
      <div className="mb-4">{typeof icon === 'string' ? icons[icon as keyof typeof icons] : icon}</div>
      <h3 className="text-lg font-semibold text-gray-900 mb-2">{title}</h3>
      {description && <p className="text-gray-500 mb-6 max-w-sm">{description}</p>}
      {action && <Button onClick={action.onClick}>{action.label}</Button>}
    </div>
  )
}
