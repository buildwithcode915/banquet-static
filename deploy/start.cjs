process.env.NODE_ENV = 'production';
process.env.HOSTNAME = '127.0.0.1';
process.env.PORT ||= '3003';
require('../.next/standalone/server.js');
