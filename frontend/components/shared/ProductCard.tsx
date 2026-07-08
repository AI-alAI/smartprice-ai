import React from 'react'
import Link from 'next/link'
import { Heart, ArrowRight } from 'lucide-react'
import { Card } from '@/components/ui/Card'
import { Button } from '@/components/ui/Button'
import { RatingStars } from './RatingStars'
import { DiscountBadge } from './DiscountBadge'
import { PriceBadge } from './PriceBadge'
import { StoreBadge } from './StoreBadge'
import { cn } from '@/lib/utils'

export interface Product {
  id: string
  name: string
  image: string
  store: {
    name: string
    logo?: string
  }
  price: number
  originalPrice?: number
  rating: number
  reviewCount?: number
  discount?: number
  category?: string
}

interface ProductCardProps {
  product: Product
  onCompare?: (productId: string) => void
  onFavorite?: (productId: string) => void
  isFavorite?: boolean
  className?: string
}

export const ProductCard = ({ product, onCompare, onFavorite, isFavorite = false, className }: ProductCardProps) => {
  return (
    <Card hover className={cn('overflow-hidden group', className)}>
      <Link href={`/product/${product.id}`}>
        <div className="relative aspect-square overflow-hidden bg-gray-100">
          <img
            src={product.image}
            alt={product.name}
            className="w-full h-full object-cover transition-transform duration-300 group-hover:scale-105"
          />
          {product.discount && (
            <div className="absolute top-3 left-3">
              <DiscountBadge discount={product.discount} />
            </div>
          )}
          <button
            onClick={(e) => {
              e.preventDefault()
              onFavorite?.(product.id)
            }}
            className="absolute top-3 right-3 p-2 bg-white/90 backdrop-blur-sm rounded-full hover:bg-white transition-colors shadow-sm"
          >
            <Heart
              className={cn('w-5 h-5', isFavorite ? 'fill-red-500 text-red-500' : 'text-gray-600')}
            />
          </button>
        </div>
      </Link>
      <div className="p-4">
        <Link href={`/product/${product.id}`}>
          <h3 className="font-semibold text-gray-900 mb-2 line-clamp-2 hover:text-primary transition-colors">
            {product.name}
          </h3>
        </Link>
        <div className="flex items-center gap-2 mb-3">
          <StoreBadge storeName={product.store.name} storeLogo={product.store.logo} size="sm" />
        </div>
        <div className="flex items-center gap-2 mb-3">
          <RatingStars rating={product.rating} size="sm" />
          {product.reviewCount && (
            <span className="text-xs text-gray-500">({product.reviewCount})</span>
          )}
        </div>
        <div className="flex items-center justify-between mb-4">
          <PriceBadge
            price={product.price}
            originalPrice={product.originalPrice}
            size="lg"
          />
        </div>
        <div className="flex gap-2">
          <Button
            variant="outline"
            size="sm"
            className="flex-1"
            onClick={() => onCompare?.(product.id)}
          >
            Compare
          </Button>
          <Link href={`/product/${product.id}`} className="flex-1">
            <Button size="sm" className="w-full">
              View Details
              <ArrowRight className="w-4 h-4 ml-2" />
            </Button>
          </Link>
        </div>
      </div>
    </Card>
  )
}
