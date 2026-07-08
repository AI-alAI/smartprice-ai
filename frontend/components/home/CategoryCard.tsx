import React from 'react'
import Link from 'next/link'
import { ArrowRight } from 'lucide-react'
import { Card } from '@/components/ui/Card'

interface CategoryCardProps {
  name: string
  icon: string
  href: string
  productCount: number
}

export const CategoryCard = ({ name, icon, href, productCount }: CategoryCardProps) => {
  return (
    <Link href={href}>
      <Card hover className="p-6 text-center group cursor-pointer">
        <div className="text-4xl mb-3">{icon}</div>
        <h3 className="font-semibold text-gray-900 mb-1 group-hover:text-primary transition-colors">
          {name}
        </h3>
        <p className="text-sm text-gray-500 mb-3">{productCount.toLocaleString()} products</p>
        <div className="flex items-center justify-center gap-1 text-primary opacity-0 group-hover:opacity-100 transition-opacity">
          <span className="text-sm font-medium">Browse</span>
          <ArrowRight className="w-4 h-4" />
        </div>
      </Card>
    </Link>
  )
}
