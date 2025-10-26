<x-app-layout>
    <x-slot name="header">
        <h2 class="font-semibold text-xl text-gray-800 dark:text-gray-200 leading-tight">
            {{ $post->title }}
        </h2>
    </x-slot>

    <div class="py-12">
        <div class="max-w-7xl mx-auto sm:px-6 lg:px-8">
            <div class="bg-white dark:bg-gray-800 overflow-hidden shadow-sm sm:rounded-lg">
                <div class="p-6 text-gray-900 dark:text-gray-100">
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
</x-app-layout>
