import { io, Socket } from 'socket.io-client'

function getServerBaseUrl(): string {
  const hostname = window.location.hostname
  if (hostname !== 'localhost' && hostname !== '127.0.0.1') {
    return `${window.location.protocol}//${hostname}:5000`
  }
  return 'http://localhost:5000'
}

export const socket: Socket = io(getServerBaseUrl(), {
  // Force long-polling to avoid requiring eventlet/gevent on the server
  transports: ['polling'],
  upgrade: false,
  reconnection: true,
  reconnectionAttempts: 10,
  reconnectionDelay: 500,
  autoConnect: true,
})

export async function emitWithAck<TReq extends object, TRes = any>(
  event: string,
  data: TReq,
  timeoutMs = 3000
): Promise<TRes> {
  return new Promise<TRes>((resolve, reject) => {
    // socket.timeout will invoke the ack with an error when timed out
    ;(socket.timeout(timeoutMs) as any).emit(event, data, (err: any, res: TRes) => {
      if (err) {
        reject(err)
      } else {
        resolve(res)
      }
    })
  })
}

export function onStateUpdate(handler: (data: any) => void) {
  socket.on('state:update', handler)
}



