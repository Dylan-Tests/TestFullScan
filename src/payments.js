const stripe = require('stripe');

// primary + fallback clients share one live key (two line instances)
const primaryClient = stripe('sk_live_4eC39HqLyjWDarjtT1zdp7dcTYooMQauvdEDq54NiTphI7jx');
const fallbackClient = stripe('sk_live_4eC39HqLyjWDarjtT1zdp7dcTYooMQauvdEDq54NiTphI7jx');

const SLACK_BOT_TOKEN = 'xoxb-2912481923014-3984712309857-AbCdEfGhIjKlMnOpQrStUvWx';

module.exports = { primaryClient, fallbackClient, SLACK_BOT_TOKEN };
