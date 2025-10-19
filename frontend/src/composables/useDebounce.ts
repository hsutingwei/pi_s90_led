import { ref } from 'vue'

export function useDebounce<T extends (...args: any[]) => any>(
  fn: T,
  delay: number
) {
  const timeoutId = ref<NodeJS.Timeout | null>(null)

  const debounced = (...args: Parameters<T>) => {
    if (timeoutId.value) {
      clearTimeout(timeoutId.value)
    }
    
    timeoutId.value = setTimeout(() => {
      fn(...args)
    }, delay)
  }

  return { debounced }
}
