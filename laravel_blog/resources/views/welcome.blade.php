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