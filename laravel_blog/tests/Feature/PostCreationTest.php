<?php

namespace Tests\Feature;

use App\Models\User;
use Illuminate\Foundation\Testing\RefreshDatabase;
use Illuminate\Foundation\Testing\WithFaker;
use Tests\TestCase;

class PostCreationTest extends TestCase
{
    use RefreshDatabase;
    use WithFaker;

    /** @test */
    public function guests_cannot_create_posts()
    {
        $response = $this->post(route('posts.store'), [
            'title' => $this->faker->sentence,
            'content' => $this->faker->paragraph,
        ]);

        $response->assertRedirect('/login');
        $this->assertDatabaseCount('posts', 0);
    }

    /** @test */
    public function authenticated_users_can_create_posts()
    {
        $user = User::factory()->create();
        $this->actingAs($user);

        $title = $this->faker->sentence;
        $content = $this->faker->paragraph;

        $response = $this->post(route('posts.store'), [
            'title' => $title,
            'content' => $content,
        ]);

        $response->assertRedirect(route('posts.index'));
        $response->assertSessionHas('success', 'Post created successfully.');
        $this->assertDatabaseHas('posts', [
            'title' => $title,
            'content' => $content,
            'user_id' => $user->id,
        ]);
    }
}
