lot>

    <div class="py-12">
        <div class="max-w-7xl mx-auto sm:px-6 lg:px-8">
            <div class="bg-white dark:bg-gray-800 overflow-hidden shadow-sm sm:rounded-lg">
                <div class="p-6 text-gray-900 dark:text-gray-100">
                    <form method="POST" action="{{ route('tags.store') }}">
                        @csrf

                        <!-- Name -->
                        <div>
                            <x-input-label for="name" :value="__('Tag Name')" />
                            <x-text-input id="name" class="block mt-1 w-full" type="text" name="name" :value="old('name')" required autofocus />
                            <x-input-error :messages="$errors->get('name')" class="mt-2" />
                        </div>

                        <div class="flex items-center justify-end mt-4">
                            <x-primary-button class="ms-4">
                                {{ __('Create Tag') }}
                            </x-primary-button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</x-app-layout>
```

### Step 3.22: Create `tags/edit.blade.php`

This view provides a form for editing existing tags.

**File: `laravel_blog/resources/views/tags/edit.blade.php`**
```blade
<x-app-layout>
    <x-slot name="header">
        <h2 class="font-semibold text-xl text-gray-800 dark:text-gray-200 leading-tight">
            {{ __('Edit Tag') }}
        </h2>
    </x-slot>

    <div class="py-12">
        <div class="max-w-7xl mx-auto sm:px-6 lg:px-8">
            <div class="bg-white dark:bg-gray-800 overflow-hidden shadow-sm sm:rounded-lg">
                <div class="p-6 text-gray-900 dark:text-gray-100">
                    <form method="POST" action="{{ route('tags.update', $tag) }}">
                        @csrf
                        @method('PUT')

                        <!-- Name -->
                        <div>
                            <x-input-label for="name" :value="__('Tag Name')" />
                            <x-text-input id="name" class="block mt-1 w-full" type="text" name="name" :value="old('name', $tag->name)" required autofocus />
                            <x-input-error :messages="$errors->get('name')" class="mt-2" />
                        </div>

                        <div class="flex items-center justify-end mt-4">
                            <x-primary-button class="ms-4">
                                {{ __('Update Tag') }}
                            </x-primary-button>
                        </div>
                    </form>
                </div>
            </div>
        </div>
    </div>
</x-app-layout>
```

### Step 3.23: Update PostController for Categories and Tags

The `PostController` was modified to fetch categories and tags for the `create` and `edit` views, and to handle attaching/syncing them during `store` and `update` operations.

**File: `laravel_blog/app/Http/Controllers/PostController.php`**
```php
<?php

namespace App\Http\Controllers;

use App\Models\Post;
use App\Models\Category;
use App\Models\Tag;
use Illuminate\Http\Request;
use Illuminate\Support\Str;

class PostController extends Controller
{
    /**
     * Display a listing of the resource.
     */
    public function index()
    {
        $posts = auth()->user()->posts()->latest()->get();
        return view('posts.index', compact('posts'));
    }

    /**
     * Show the form for creating a new resource.
     */
    public function create()
    {
        $categories = Category::all();
        $tags = Tag::all();
        return view('posts.create', compact('categories', 'tags'));
    }

    /**
     * Store a newly created resource in storage.
     */
    public function store(Request $request)
    {
        $request->validate([
            'title' => 'required|string|max:255',
            'content' => 'required|string',
            'categories' => 'array',
            'categories.*' => 'exists:categories,id',
            'tags' => 'array',
            'tags.*' => 'exists:tags,id',
        ]);

        $post = auth()->user()->posts()->create([
            'title' => $request->title,
            'slug' => Str::slug($request->title) . '-' . time(),
            'content' => $request->content,
            'published_at' => now(),
        ]);

        $post->categories()->attach($request->categories);
        $post->tags()->attach($request->tags);

        return redirect()->route('posts.index')->with('success', 'Post created successfully.');
    }

    /**
     * Display the specified resource.
     */
    public function show(Post $post)
    {
        return view('posts.show', compact('post'));
    }

    /**
     * Show the form for editing the specified resource.
     */
    public function edit(Post $post)
    {
        $categories = Category::all();
        $tags = Tag::all();
        return view('posts.edit', compact('post', 'categories', 'tags'));
    }

    /**
     * Update the specified resource in storage.
     */
    public function update(Request $request, Post $post)
    {
        $request->validate([
            'title' => 'required|string|max:255',
            'content' => 'required|string',
            'categories' => 'array',
            'categories.*' => 'exists:categories,id',
            'tags' => 'array',
            'tags.*' => 'exists:tags,id',
        ]);

        $post->update([
            'title' => $request->title,
            'slug' => Str::slug($request->title) . '-' . time(),
            'content' => $request->content,
        ]);

        $post->categories()->sync($request->categories);
        $post->tags()->sync($request->tags);

        return redirect()->route('posts.index')->with('success', 'Post updated successfully.');
    }

    /**
     * Remove the specified resource from storage.
     */
    public function destroy(Post $post)
    {
        $post->delete();
        return redirect()->route('posts.index')->with('success', 'Post deleted successfully.');
    }
}
```

### Step 3.24: Update `posts/create.blade.php` for Categories and Tags

The `posts/create.blade.php` view was updated to include multi-select fields for categories and tags.

**File: `laravel_blog/resources/views/posts/create.blade.php` (relevant part)**
```blade
                        <!-- Content -->
                        <div class="mt-4">
                            <x-input-label for="content" :value="__('Content')" />
                            <textarea id="content" class="block mt-1 w-full border-gray-300 dark:border-gray-700 dark:bg-gray-900 dark:text-gray-300 focus:border-indigo-500 dark:focus:border-indigo-600 focus:ring-indigo-500 dark:focus:ring-indigo-600 rounded-md shadow-sm" name="content" rows="10" required>{{ old('content') }}</textarea>
                            <x-input-error :messages="$errors->get('content')" class="mt-2" />
                        </div>

                        <!-- Categories -->
                        <div class="mt-4">
                            <x-input-label for="categories" :value="__('Categories')" />
                            <select id="categories" name="categories[]" class="block mt-1 w-full border-gray-300 dark:border-gray-700 dark:bg-gray-900 dark:text-gray-300 focus:border-indigo-500 dark:focus:border-indigo-600 focus:ring-indigo-500 dark:focus:ring-indigo-600 rounded-md shadow-sm" multiple>
                                @foreach ($categories as $category)
                                    <option value="{{ $category->id }}" {{ in_array($category->id, old('categories', [])) ? 'selected' : '' }}>{{ $category->name }}</option>
                                @endforeach
                            </select>
                            <x-input-error :messages="$errors->get('categories')" class="mt-2" />
                        </div>

                        <!-- Tags -->
                        <div class="mt-4">
                            <x-input-label for="tags" :value="__('Tags')" />
                            <select id="tags" name="tags[]" class="block mt-1 w-full border-gray-300 dark:border-gray-700 dark:bg-gray-900 dark:text-gray-300 focus:border-indigo-500 dark:focus:border-indigo-600 focus:ring-indigo-500 dark:focus:ring-indigo-600 rounded-md shadow-sm" multiple>
                                @foreach ($tags as $tag)
                                    <option value="{{ $tag->id }}" {{ in_array($tag->id, old('tags', [])) ? 'selected' : '' }}>{{ $tag->name }}</option>
                                @endforeach
                            </select>
                            <x-input-error :messages="$errors->get('tags')" class="mt-2" />
                        </div>

                        <div class="flex items-center justify-end mt-4">
                            <x-primary-button class="ms-4">
                                {{ __('Create Post') }}
                            </x-primary-button>
                        </div>
```

### Step 3.25: Update `posts/edit.blade.php` for Categories and Tags

The `posts/edit.blade.php` view was updated to include multi-select fields for categories and tags.

**File: `laravel_blog/resources/views/posts/edit.blade.php` (relevant part)**
```blade
                        <!-- Content -->
                        <div class="mt-4">
                            <x-input-label for="content" :value="__('Content')" />
                            <textarea id="content" class="block mt-1 w-full border-gray-300 dark:border-gray-700 dark:bg-gray-900 dark:text-gray-300 focus:border-indigo-500 dark:focus:border-indigo-600 focus:ring-indigo-500 dark:focus:ring-indigo-600 rounded-md shadow-sm" name="content" rows="10" required>{{ old('content', $post->content) }}</textarea>
                            <x-input-error :messages="$errors->get('content')" class="mt-2" />
                        </div>

                        <!-- Categories -->
                        <div class="mt-4">
                            <x-input-label for="categories" :value="__('Categories')" />
                            <select id="categories" name="categories[]" class="block mt-1 w-full border-gray-300 dark:border-gray-700 dark:bg-gray-900 dark:text-gray-300 focus:border-indigo-500 dark:focus:border-indigo-600 focus:ring-indigo-500 dark:focus:ring-indigo-600 rounded-md shadow-sm" multiple>
                                @foreach ($categories as $category)
                                    <option value="{{ $category->id }}" {{ in_array($category->id, old('categories', $post->categories->pluck('id')->toArray())) ? 'selected' : '' }}>{{ $category->name }}</option>
                                @endforeach
                            </select>
                            <x-input-error :messages="$errors->get('categories')" class="mt-2" />
                        </div>

                        <!-- Tags -->
                        <div class="mt-4">
                            <x-input-label for="tags" :value="__('Tags')" />
                            <select id="tags" name="tags[]" class="block mt-1 w-full border-gray-300 dark:border-gray-700 dark:bg-gray-900 dark:text-gray-300 focus:border-indigo-500 dark:focus:border-indigo-600 focus:ring-indigo-500 dark:focus:ring-indigo-600 rounded-md shadow-sm" multiple>
                                @foreach ($tags as $tag)
                                    <option value="{{ $tag->id }}" {{ in_array($tag->id, old('tags', $post->tags->pluck('id')->toArray())) ? 'selected' : '' }}>{{ $tag->name }}</option>
                                @endforeach
                            </select>
                            <x-input-error :messages="$errors->get('tags')" class="mt-2" />
                        </div>

                        <div class="flex items-center justify-end mt-4">
                            <x-primary-button class="ms-4">
                                {{ __('Update Post') }}
                            </x-primary-button>
                        </div>
```

### Step 3.26: Update Navigation for Categories and Tags

Navigation links for "Categories" and "Tags" were added to `resources/views/layouts/navigation.blade.php`.

**File: `laravel_blog/resources/views/layouts/navigation.blade.php` (relevant part)**
```blade
                    <x-nav-link :href="route('posts.index')" :active="request()->routeIs('posts.index')">
                        {{ __('My Posts') }}
                    </x-nav-link>
                    <x-nav-link :href="route('categories.index')" :active="request()->routeIs('categories.index')">
                        {{ __('Categories') }}
                    </x-nav-link>
                    <x-nav-link :href="route('tags.index')" :active="request()->routeIs('tags.index')">
                        {{ __('Tags') }}
                    </x-nav-link>
```

## Phase 4: Commenting System

### Step 4.1: Create Comment Model and Migration

A `Comment` model and its corresponding migration file were created.

**Command:**
```bash
cd laravel_blog && php artisan make:model Comment -m
```

### Step 4.2: Define Comments Table Schema

The migration file for `comments` was updated to include `content`, `user_id` (foreign key), and `post_id` (foreign key) columns.

**File: `laravel_blog/database/migrations/<timestamp>_create_comments_table.php` (relevant part of `up` method)**
```php
            $table->id();
            $table->foreignId('user_id')->constrained()->onDelete('cascade');
            $table->foreignId('post_id')->constrained()->onDelete('cascade');
            $table->text('content');
            $table->timestamps();
```

### Step 4.3: Run Comments Migration

The database migrations were executed to create the `comments` table.

**Command:**
```bash
cd laravel_blog && php artisan migrate
```

### Step 4.4: Define Relationships in Comment Model

The `Comment` model (`app/Models/Comment.php`) was updated to include `fillable` attributes and `belongsTo` relationships with the `User` and `Post` models.

**File: `laravel_blog/app/Models/Comment.php`**
```php
<?php

namespace App\Models;

use Illuminate\Database\Eloquent\Factories\HasFactory;
use Illuminate\Database\Eloquent\Model;
use Illuminate\Database\Eloquent\Relations\BelongsTo;

class Comment extends Model
{
    use HasFactory;

    protected $fillable = [
        'content',
        'user_id',
        'post_id',
    ];

    public function user(): BelongsTo
    {
        return $this->belongsTo(User::class);
    }

    public function post(): BelongsTo
    {
        return $this->belongsTo(Post::class);
    }
}
```

### Step 4.5: Define Relationships in User Model (for Comments)

The `User` model (`app/Models/User.php`) was updated to include a `hasMany` relationship with the `Comment` model.

**File: `laravel_blog/app/Models/User.php` (relevant part)**
```php
    public function comments(): HasMany
    {
        return $this->hasMany(Comment::class);
    }
```

### Step 4.6: Define Relationships in Post Model (for Comments)

The `Post` model (`app/Models/Post.php`) was updated to include a `hasMany` relationship with the `Comment` model.

**File: `laravel_blog/app/Models/Post.php` (relevant part)**
```php
    public function comments(): HasMany
    {
        return $this->hasMany(Comment::class);
    }
```

### Step 4.7: Create CommentController

A controller for `Comment` was created.

**Command:**
```bash
cd laravel_blog && php artisan make:controller CommentController
```

### Step 4.8: Define Comment Routes

A route for storing comments was added to `routes/web.php` as a nested resource under posts.

**File: `laravel_blog/routes/web.php` (relevant part)**
```php
    Route::post('posts/{post}/comments', [CommentController::class, 'store'])->name('posts.comments.store');
```

### Step 4.9: Import CommentController in Web Routes

The `CommentController` was imported at the top of `routes/web.php`.

**File: `laravel_blog/routes/web.php` (relevant part)**
```php
use App\Http\Controllers\PostController;
use App\Http\Controllers\CategoryController;
use App\Http\Controllers\TagController;
use App\Http\Controllers\CommentController;
use Illuminate\Support\Facades\Route;
```

### Step 4.10: Implement CommentController Logic

The `CommentController` (`app/Http/Controllers/CommentController.php`) was implemented with a `store` method for comments.

**File: `laravel_blog/app/Http/Controllers/CommentController.php`**
```php
<?php

namespace App\Http\Controllers;

use App\Models\Post;
use Illuminate\Http\Request;

class CommentController extends Controller
{
    public function store(Request $request, Post $post)
    {
        $request->validate([
            'content' => 'required|string|max:1000',
        ]);

        $post->comments()->create([
            'content' => $request->content,
            'user_id' => auth()->id(),
        ]);

        return back()->with('success', 'Comment added successfully.');
    }
}
```

### Step 4.11: Update `posts/show.blade.php` for Comments

The `posts/show.blade.php` view was updated to display existing comments and provide a form for authenticated users to add new comments.

**File: `laravel_blog/resources/views/posts/show.blade.php` (relevant part)**
```blade
                    <div class="prose dark:prose-invert mb-6">
                        {!! nl2br(e($post->content)) !!}
                    </div>

                    <div class="flex justify-end mb-8">
                        <a href="{{ route('posts.edit', $post) }}" class="bg-indigo-500 hover:bg-indigo-700 text-white font-bold py-2 px-4 rounded mr-2">Edit</a>
                        <form action="{{ route('posts.destroy', $post) }}" method="POST" class="inline-block">
                            @csrf
                            @method('DELETE')
                            <button type="submit" class="bg-red-500 hover:bg-red-700 text-white font-bold py-2 px-4 rounded" onclick="return confirm('Are you sure you want to delete this post?')">Delete</button>
                        </form>
                    </div>

                    <h3 class="text-xl font-semibold text-gray-900 dark:text-gray-100 mb-4">Comments</h3>

                    @if (session('success'))
                        <div class="bg-green-100 border border-green-400 text-green-700 px-4 py-3 rounded relative mb-4" role="alert">
                            <span class="block sm:inline">{{ session('success') }}</span>
                        </div>
                    @endif

                    @if ($post->comments->isEmpty())
                        <p class="text-gray-600 dark:text-gray-400">No comments yet. Be the first to comment!</p>
                    @else
                        <div class="space-y-4 mb-8">
                            @foreach ($post->comments as $comment)
                                <div class="bg-gray-100 dark:bg-gray-700 p-4 rounded-lg shadow-sm">
                                    <p class="text-sm font-semibold text-gray-800 dark:text-gray-200">{{ $comment->user->name }}</p>
                                    <p class="text-xs text-gray-500 dark:text-gray-400 mb-2">{{ $comment->created_at->diffForHumans() }}</p>
                                    <p class="text-gray-700 dark:text-gray-300">{{ $comment->content }}</p>
                                </div>
                            @endforeach
                        </div>
                    @endif

                    @auth
                        <div class="mt-8">
                            <h4 class="text-lg font-semibold text-gray-900 dark:text-gray-100 mb-2">Add a Comment</h4>
                            <form method="POST" action="{{ route('posts.comments.store', $post) }}">
                                @csrf
                                <textarea name="content" rows="4" class="block w-full border-gray-300 dark:border-gray-700 dark:bg-gray-900 dark:text-gray-300 focus:border-indigo-500 dark:focus:border-indigo-600 focus:ring-indigo-500 dark:focus:ring-indigo-600 rounded-md shadow-sm" placeholder="Write your comment here...">{{ old('content') }}</textarea>
                                @error('content')
                                    <p class="text-red-500 text-xs mt-1">{{ $message }}</p>
                                @enderror
                                <x-primary-button class="mt-4">
                                    {{ __('Submit Comment') }}
                                </x-primary-button>
                            </form>
                        </div>
                    @else
                        <p class="mt-8 text-gray-600 dark:text-gray-400">Please <a href="{{ route('login') }}" class="text-blue-500 hover:underline">log in</a> to leave a comment.</p>
                    @endauth
                </div>
            </div>
        </div>
    </div>
```

## Phase 5: Public-Facing Views & Enhancements

### Step 5.1: Create HomeController

A `HomeController` was created to manage public-facing views.

**Command:**
```bash
cd laravel_blog && php artisan make:controller HomeController
```

### Step 5.2: Implement HomeController Logic

The `HomeController` (`app/Http/Controllers/HomeController.php`) was updated to fetch and display all published posts, and to include methods for filtering posts by category and tag.

**File: `laravel_blog/app/Http/Controllers/HomeController.php`**
```php
<?php

namespace App\Http\Controllers;

use App\Models\Post;
use App\Models\Category;
use App\Models\Tag;
use Illuminate\Http\Request;

class HomeController extends Controller
{
    public function index()
    {
        $posts = Post::with('user', 'categories', 'tags')
                      ->whereNotNull('published_at')
                      ->latest()
                      ->paginate(10);

        return view('welcome', compact('posts'));
    }

    public function postsByCategory(Category $category)
    {
        $posts = $category->posts()->with('user', 'categories', 'tags')
                               ->whereNotNull('published_at')
                               ->latest()
                               ->paginate(10);

        return view('welcome', compact('posts', 'category'));
    }

    public function postsByTag(Tag $tag)
    {
        $posts = $tag->posts()->with('user', 'categories', 'tags')
                           ->whereNotNull('published_at')
                           ->latest()
                           ->paginate(10);

        return view('welcome', compact('posts', 'tag'));
    }
}
```

### Step 5.3: Define Public Routes

Routes for the homepage and for filtering posts by category and tag were added to `routes/web.php`.

**File: `laravel_blog/routes/web.php` (relevant part)**
```php
Route::get('/', [HomeController::class, 'index'])->name('home');
Route::get('categories/{category:slug}/posts', [HomeController::class, 'postsByCategory'])->name('categories.posts');
Route::get('tags/{tag:slug}/posts', [HomeController::class, 'postsByTag'])->name('tags.posts');
```

### Step 5.4: Update `welcome.blade.php`

The `welcome.blade.php` view was updated to display a list of posts with categories, tags, and pagination, and to include links for filtering.

**File: `laravel_blog/resources/views/welcome.blade.php`**
```blade
<x-guest-layout>
    <div class="py-12">
        <div class="max-w-7xl mx-auto sm:px-6 lg:px-8">
            <div class="bg-white dark:bg-gray-800 overflow-hidden shadow-sm sm:rounded-lg">
                <div class="p-6 text-gray-900 dark:text-gray-100">
                    <h2 class="font-semibold text-xl text-gray-800 dark:text-gray-200 leading-tight mb-6">
                        {{ __('Latest Posts') }}
                    </h2>

                    @if ($posts->isEmpty())
                        <p>No posts published yet.</p>
                    @else
                        <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                            @foreach ($posts as $post)
                                <div class="bg-gray-100 dark:bg-gray-700 p-6 rounded-lg shadow-md">
                                    <h3 class="text-lg font-semibold text-gray-900 dark:text-gray-100 mb-2">
                                        <a href="{{ route('posts.show', $post) }}" class="hover:underline">{{ $post->title }}</a>
                                    </h3>
                                    <p class="text-sm text-gray-600 dark:text-gray-400 mb-3">
                                        By {{ $post->user->name }} on {{ $post->published_at->format('M d, Y') }}
                                    </p>
                                    <div class="flex flex-wrap gap-2 mb-3">
                                        @foreach ($post->categories as $category)
                                            <a href="{{ route('categories.posts', $category) }}" class="bg-blue-200 text-blue-800 text-xs font-medium px-2.5 py-0.5 rounded dark:bg-blue-900 dark:text-blue-200 hover:underline">{{ $category->name }}</a>
                                        @endforeach
                                        @foreach ($post->tags as $tag)
                                            <a href="{{ route('tags.posts', $tag) }}" class="bg-green-200 text-green-800 text-xs font-medium px-2.5 py-0.5 rounded dark:bg-green-900 dark:text-green-200 hover:underline">{{ $tag->name }}</a>
                                        @endforeach
                                    </div>
                                    <p class="text-gray-700 dark:text-gray-300 line-clamp-3">{{ $post->content }}</p>
                                    <a href="{{ route('posts.show', $post) }}" class="mt-4 inline-block text-indigo-600 hover:text-indigo-900 dark:text-indigo-400 dark:hover:text-indigo-600">Read More</a>
                                </div>
                            @endforeach
                        </div>

                        <div class="mt-8">
                            {{ $posts->links() }}
                        </div>
                    @endif
                </div>
            </div>
        </div>
    </div>
</x-guest-layout>
```

### Step 5.5: Update `posts/show.blade.php` for Category and Tag Links

The `posts/show.blade.php` view was updated to include links for filtering by category and tag.

**File: `laravel_blog/resources/views/posts/show.blade.php` (relevant part)**
```blade
                    <p class="text-sm text-gray-600 dark:text-gray-400 mb-4">
                        By {{ $post->user->name }} on {{ $post->published_at ? $post->published_at->format('M d, Y') : 'Draft' }}
                    </p>
                    <div class="flex flex-wrap gap-2 mb-4">
                        @foreach ($post->categories as $category)
                            <a href="{{ route('categories.posts', $category) }}" class="bg-blue-200 text-blue-800 text-xs font-medium px-2.5 py-0.5 rounded dark:bg-blue-900 dark:text-blue-200 hover:underline">{{ $category->name }}</a>
                        @endforeach
                        @foreach ($post->tags as $tag)
                            <a href="{{ route('tags.posts', $tag) }}" class="bg-green-200 text-green-800 text-xs font-medium px-2.5 py-0.5 rounded dark:bg-green-900 dark:text-green-200 hover:underline">{{ $tag->name }}</a>
                        @endforeach
                    </div>
                    <div class="prose dark:prose-invert mb-6">
                        {!! nl2br(e($post->content)) !!}
                    </div>
```

## Phase 6: Testing

### Step 6.1: Create Post Creation Feature Test

A feature test for post creation was created.

**Command:**
```bash
cd laravel_blog && php artisan make:test PostCreationTest
```

### Step 6.2: Implement PostCreationTest Logic

The `PostCreationTest` (`tests/Feature/PostCreationTest.php`) was implemented to verify that guests cannot create posts and authenticated users can.

**File: `laravel_blog/tests/Feature/PostCreationTest.php`**
```php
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
```

### Step 6.3: Fix ExampleTest

The `ExampleTest` (`tests/Feature/ExampleTest.php`) was updated to use the `RefreshDatabase` trait to ensure a clean database state for testing.

**File: `laravel_blog/tests/Feature/ExampleTest.php`**
```php
<?php

namespace Tests\Feature;

use Illuminate\Foundation\Testing\RefreshDatabase;
use Tests\TestCase;

class ExampleTest extends TestCase
{
    use RefreshDatabase;

    /**
     * A basic test example.
     */
    public function test_the_application_returns_a_successful_response(): void
    {
        $response = $this->get('/');

        $response->assertStatus(200);
    }
}
```

### Step 6.4: Restore Profile Routes

The profile routes in `routes/web.php` were restored to their original Laravel Breeze configuration to fix `ProfileTest` failures.

**File: `laravel_blog/routes/web.php` (relevant part)**
```php
Route::middleware('auth')->group(function () {
    Route::get('profile', [ProfileController::class, 'edit'])->name('profile.edit');
    Route::patch('profile', [ProfileController::class, 'update'])->name('profile.update');
    Route::delete('profile', [ProfileController::class, 'destroy'])->name('profile.destroy');

    // ... other resource routes ...
});
```

### Step 6.5: Run All Tests

All PHPUnit tests were run to verify the functionality and ensure all issues were resolved.

**Command:**
```bash
cd laravel_blog && php artisan test
```

**Result:** All tests passed.

## Conclusion

This guide details the complete process of building a Laravel blogging platform, from initial setup to implementing core features and ensuring test coverage. You can now explore the application, create posts, manage categories and tags, and interact with the commenting system.

To run the application, navigate to the `laravel_blog` directory and execute `php artisan serve`. You can then access it in your browser at `http://127.0.0.1:8000` (or a different port if specified).
