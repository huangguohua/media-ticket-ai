package com.media.toolgateway;

import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
public class ChatController {
    @GetMapping("/health")
    public Map<String, String> health() {
        return Map.of("status", "ok");
    }

    @PostMapping("/chat")
    public Map<String, String> chat(@RequestBody Map<String, String> body) {
        String message = body.getOrDefault("message", "");
        return Map.of("reply", "echo: " + message);
    }
}
