export function useThrottle<T extends (...args: any[]) => void>(
  fn: T,
  waitMs = 300
) {
  let lastCallTime = 0
  let timeoutId: any = null
  let lastArgs: any[] | null = null

  const throttled = (...args: Parameters<T>) => {
    const now = Date.now()
    const remaining = waitMs - (now - lastCallTime)

    lastArgs = args

    if (remaining <= 0) {
      lastCallTime = now
      if (timeoutId) {
        clearTimeout(timeoutId)
        timeoutId = null
      }
      fn(...args)
    } else if (!timeoutId) {
      timeoutId = setTimeout(() => {
        lastCallTime = Date.now()
        timeoutId = null
        if (lastArgs) {
          fn(...(lastArgs as Parameters<T>))
          lastArgs = null
        }
      }, remaining)
    }
  }

  const cancel = () => {
    if (timeoutId) {
      clearTimeout(timeoutId)
      timeoutId = null
    }
    lastArgs = null
  }

  return { throttled, cancel }
}


