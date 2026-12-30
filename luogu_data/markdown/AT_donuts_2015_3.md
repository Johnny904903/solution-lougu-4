# AT_donuts_2015_3 行列のできるドーナツ屋

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_donuts_2015_3

## 题目描述

在甜甜圈小镇里，有一家每天都排长队的超人气甜甜圈店。现在有 $N$ 个人在这家甜甜圈店排队。排队的人担心在排到自己之前甜甜圈就会卖完。于是甜甜圈店的店长决定计算表示每个人不安程度的「不安度」。

设第 $i$ 个人的身高为 $H_i$，第 $i$ 个人的「不安度」即为「第 $i$ 个人向前看时看到的人数」。第 $i$ 个人向前看时看到第 $j$ 个人需要满足以下条件。

- 第 $j$ 个人需要排在第 $i$ 个人的前面，也即 $j<i$。
- 第 $i$ 个人与第 $j$ 个人之间没有人比第 $j$ 个人更高，也即不存在 $k$ 同时满足 $j<k<i$ 和 $H_j<H_k$。

例如，如果排队的人从前往后的身高分别为 $2,5,3,4,1$，那么排在最后的人向前看时可以看到排在第 $2$ 和第 $4$ 的两人，因此第 $5$ 个人的「不安度」就为 $2$。

## 输入格式

第一行一个正整数 $N$，表示排队的人数。

第二行 $N$ 个正整数，第 $i$ 个数 $H_i$ 表示第 $i$ 个人的身高。

## 输出格式

共 $N$ 行，第 $i$ 行包含一个整数，表示第 $i$ 个人的「不安度」。

末尾额外输出一个空行。

## 样例

### 样例输入 #1

```text
5
2 5 3 4 1
```

### 样例输出 #1

```text
0
1
1
2
2
```

### 样例输入 #2

```text
1
1000000
```

### 样例输出 #2

```text
0
```

### 样例输入 #3

```text
8
66 52 56 32 27 50 72 23
```

### 样例输出 #3

```text
0
1
2
2
3
4
3
1
```

## 提示

对于 $10\%$ 的测试数据，满足 $N\leqslant100$；

对于 $40\%$ 的测试数据，满足 $N\leqslant5000$；

对于 $100\%$ 的测试数据，满足 $1\leqslant N\leqslant10^5$ 且 $1\leqslant H_i\leqslant10^6$。

## 题解（共 9 篇，已抓取 9 篇）

### 题解 1：AT_donuts_2015_3 题解

- 作者：ikunTLE（UID 890515）
- 发布时间：2024-08-02 18:41
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/8n592l58

[题目传送门](https://www.luogu.com.cn/problem/AT_donuts_2015_3)

### 题目大意

有 $N$ 个人在排队，第 $i$ 个人的身高是 $H_i$，请求出第 $i$ 个人向前能看到多少个人（需满足依次越来越高）。

### 思路

考虑使用**单调栈**。用单调栈维护一个身高递减的序列，第 $i$ 个答案就是当前栈的长度。

**AC CODE**

```cpp
#include<bits/stdc++.h>
using namespace std;
int read(){int x=0;char f=1,ch=getchar();while(ch<'0'||ch>'9'){if(ch=='-')f=-1;ch=getchar();}while(ch>='0'&&ch<='9')x=x*10+ch-'0',ch=getchar();return x*f;}
const int N=1e5+10;
int a[N];
stack<int>st;
int main(){
	int n=read();
	for(int i=1;i<=n;++i){
		a[i]=read();
		printf("%llu\n",st.size());
		while(!st.empty()&&st.top()<a[i])
			st.pop();
		st.push(a[i]);
	}
	return 0;
}
```

---

### 题解 2：AT_donuts_2015_3 的题解

- 作者：osfly（UID 339299）
- 发布时间：2023-07-13 09:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mgzrb1ve

根据题意，发现我们要维护一个身高递减的序列。

因此，我们可以直接使用单调栈维护第 $i$ 个人能看到的人数即可。

答案就是当前栈内的元素数量。

注意应先输出答案再将当前高度入栈。

```cpp
#include<cstdio>
int n;
int h[100010];
int st[100010];
int top;
int main()
{
	scanf("%d",&n);
	for(int i=1;i<=n;i++)
	{
		scanf("%d",&h[i]);
		printf("%d\n",top);
		while(top>0&&st[top]<h[i]) top--;
		st[++top]=h[i];
	}
	return 0;
}
```

---

### 题解 3：AT_donuts_2015_3 题解

- 作者：Great_Neck_South（UID 546301）
- 发布时间：2023-03-30 20:50
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8zxp4khw

### AT_donuts_2015_3 题解

算法：单调栈。

暴力：

很好做，二重循环枚举两个端点，然后用倍增表求出区间最小值，然后判断即可。可以拿到 $40$ 分。

正解：

考虑单调栈。

对于 $i$ 元素，我们需要找到第一个 $j$ 使得 $a_j$ 大于 $a_i$。明显可以用单调队列完成。

此时对于 $i$ 到 $j$ 之间的每一个元素，这个人的不安度就会加 $1$。

最后用前缀和和差分计算每个人的不安度，然后就做完了。

预计得分 $100$ 分。

code：
```cpp
#include<bits/stdc++.h>
using namespace std;

const int maxn=1e5+10;
int a[maxn];
int r[maxn];
int sum[maxn];

int main(){
	int n;
	scanf("%d",&n);
	
	for (int i=1;i<=n;i++){
		scanf("%d",&a[i]);
	}
	
	a[n+1]=1e9+7;
	
	stack<int> st;
	while (!st.empty()) st.pop();
	st.push(n+1);
	
	for (int i=n;i>=1;i--){
		while (!st.empty()&&a[i]>a[st.top()]) st.pop();
		
		r[i]=st.top();
		st.push(i);
	}	

	for (int i=1;i<=n;i++){
		sum[i+1]++;
		sum[r[i]+1]--;
	}
	
	for (int i=1;i<=n;i++){
		sum[i]+=sum[i-1];
		printf("%d\n",sum[i]);
	}
	return 0;
}
```

---

### 题解 4：题解：AT_donuts_2015_3 行列のできるドーナツ屋

- 作者：zmn1016（UID 974048）
- 发布时间：2025-06-17 14:15
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/gh1gvu3u

## 题意
有 $N$ 个人在排队，每个人都有身高，要求出第 $i$ 个人向前能看到多少个人（要满足依次越来越高）。

## 方法 $1$ 思路
此题是 [单调栈](http://oi-wiki.com/ds/monotonous-stack/) 模板题。用单调栈维护一个身高一次递减的序列，第 $i$ 个答案为当前栈的长度。


## 代码
```
#include <bits/stdc++.h>
using namespace std;
stack <int> q;
int a[100001], n;
int main () {
	ios :: sync_with_stdio (0);
	cin.tie (0);
  cout.tie (0);
	cin >> n;
	for (int i = 1; i <= n; i++) {
		cin >> a[i];
		cout << q.size () << endl;
		while (q.size () && q.top () < a[i]) q.pop ();
		q.push (a[i]);
	}
	return 0;
}
```

## 方法 $2$ 思路
再讲一种思路，线段数。
1. 构建
    * 线段树的每个节点表示一个区间，根节点表示整个区间 ``[0, N-1]``。每个内部节点将区间分为左右两部分，分别由左右子节点表示，直到叶子节点表示单个元素。
    * 每个节点存储区间最大值。叶子节点存储元素值，内部节点的值由其子节点的值合并得到。
2. 查询
    * 当查询某个区间 ``[l, r]`` 的信息时，从根节点开始查找。若节点的区间在查询区间内，则返回该节点值。
    * 若当前节点的区间部分包含查询区间，将查询分解为对左右子节点的查询。
3. 更新
    * 更新某个元素的值时，得向上更新路径上所有节点的值，使节点维护的始终正确。
## 代码
```
#include<bits/stdc++.h>
using namespace std;
struct Node {
	vector<int>g;
	int n;
	Node(const vector<int>&arr) {
		n=arr.size();
		g.resize(4*n);
		build(1,0,n-1,arr);
	}
	void build(int xx,int start,int end,const vector<int>&arr) {
		if(start==end) {
			g[xx]=arr[start];
			return;
		}
		int mid=(start+end)/2;
		build(2*xx,start,mid,arr);
		build(2*xx+1,mid+1,end,arr);
		g[xx]=max(g[2*xx],g[2*xx+1]);
	}
	int query(int l,int r) {
		return query(1,0,n-1,l,r);
	}
	int query(int xx,int start,int end,int l,int r) {
		if(r<start||l>end) {
			return 0;
		}
		if(l<=start&&end<=r) {
			return g[xx];
		}
		int mid=(start+end)/2;
		int ll=query(2*xx,start,mid,l,r);
		int rr=query(2*xx+1,mid+1,end,l,r);
		return max(ll,rr);
	}
};
int main() {
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	int n;
	cin>>n;
	vector<int>A(n);
	for(int i=0; i<n; i++) {
		cin>>A[i];
	}
	Node segTree(A);
	stack<int>st;
	vector<int>res(n,0);
	for(int i=0; i<n; i++) {
		while(!st.empty()) {
			int j=st.top();
			int maxx=segTree.query(j+1,i-1);
			if(maxx>A[j]) {
				st.pop();
			} else {
				break;
			}
		}
		res[i]=st.size();
		st.push(i);
	}
	for(int i=0; i<n; i++) {
		cout<<res[i]<<endl;
	}
	cout<<endl;
	return 0;
}

```

---

### 题解 5：题解：AT_donuts_2015_3 行列のできるドーナツ屋

- 作者：yyycj（UID 1201331）
- 发布时间：2025-02-08 17:06
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9z0k11ym

## [题目传送门](https://atcoder.jp/contests/donuts-2015/tasks/donuts_2015_3)

## 题目简述
有 $n$ 个人排队，第 $1$ 个人排在最前面，他们的身高分别为 $H_{1} \sim H_{n}$。求对于每个 $i \in [1,n]$，第 $i$ 个人向前看能看到几个人，并且看到的人里面最前面的人的身高是看到的人里面最高的。

## 主要思路
采用单调栈的算法，本题与洛谷主题库 [P2866 [USACO06NOV] Bad Hair Day S](https://www.luogu.com.cn/problem/P2866) 几乎相同，只不过操作顺序反了过来，答案变成了依次输出。

单调栈的主要思想即在栈内保持一个单调的序列，在本题中每次输出的答案即栈内的元素数，因为在这一个序列中，不管当前人的身高多高，栈内的人他都能看见。最后不断弹掉栈顶直到空栈或栈顶的人的身高大于等于当前人的身高，保持序列的单调性。

由于 `stack` 与 `queue` 一样效率都不高，所以建议手写，并且本题中操作也只有 `push()` 与 `pop()` 两种操作。

### 时间复杂度
$O(n)$

## AC Code
```cpp
#include<cstdio>
#include<iostream>
using namespace std;

#ifdef ONLINE_JUDGE
#define getchar getchar_unlocked
#endif

#define endl '\n'
#define pc putchar
#define gc getchar
typedef long long ll;
const int N = 1e5 + 10;
const int INF = 0x3f3f3f3f;
#define rep(i, a, b) for (int i = a; i <= b; i++)
#define repr(i, a, b) for (int i = a; i >= b; i--)
void print(int x) { if (x < 0) { pc('-'); x = -x; }if (x > 9) { print(x / 10); }pc(char(x % 10 + 48)); }
inline int read_int() { int f = 1, x = 0; char ch = gc(); while (!isdigit(ch)) { if (ch == '-')f = -1; ch = gc(); }while (isdigit(ch)) { x = (x << 1) + (x << 3) + (ch ^ 48); ch = gc(); }return x * f; }
// ----------------------------

// ----------------------------
int st[N];
// ----------------------------


int main() {
	int n = read_int(); 
	// ----------------------------
	int h, top = 0;
	rep(i, 1, n) {
		h = read_int();
		print(int(top));
		pc('\n');
		while (top > 0 && st[top] < h) --top;
		st[++top] = h;
	}
	return 0;
}
/*
				 .-~~~~~~~~~-._       _.-~~~~~~~~~-.
			 __.'              ~.   .~              `.__
		   .'//   A    C    之   \./  之    真    理  \`.
		 .'//                     |                     \`.
	   .'// .-~"""""""~~~~-._     |     _,-~~~~"""""""~-. \`.
	 .'//.-"                 `-.  |  .-'                 "-.\`.
   .'//______.============-..   \ | /   ..-============.______\`.
 .'______________________________\|/______________________________`.
*/
```

## 后言
建议降黄，正文中提到的 P2866 也是黄。

---

### 题解 6：题解：AT_donuts_2015_3 行列のできるドーナツ屋

- 作者：Rainbow_SYX（UID 866617）
- 发布时间：2024-12-05 22:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/lx3gz38f

## 题意
有 $N$ 个人在排队，第 $i$ 个人的身高是 $H_i$，问第 $i$ 个人能看到前面几个人。
## 思路
考虑使用单调栈，原理就是每一次把 $H_i$ 加入栈中前，弹出栈中所有小于等于 $H_i$ 的元素（因为已经被 $H_i$ 挡住看不见了），这样的话，每一个人的「不安度」就是当前还未操作时栈的长度。
## 代码

```cpp
#include<bits/stdc++.h>
#define int long long 
using namespace std;
stack<int> st;
int n,a[100005];
signed main()
{
	cin.tie(0);ios::sync_with_stdio(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++)
	{
		cin>>a[i];
		cout<<st.size()<<"\n";
		while(!st.empty() && st.top()<a[i]) st.pop();
		st.push(a[i]);
	}
	return 0;
}
```

---

### 题解 7：题解：AT_donuts_2015_3 行列のできるドーナツ屋

- 作者：#SUSPENDED#（UID 910642）
- 发布时间：2024-06-09 22:54
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/ilnm6qxd

## 前言：
竟然有如此水的绿题。

## 思路：

这是一道非常经典的单调栈问题。

我们可以发现题目要我们来维护一个身高递减的序列。

所以，我们可以直接使用单调栈维护第 $i$ 个人来看见所有的人数。

最后再输出 $sum$ 即可。

## AC Code：

```cpp
#include <bits/stdc++.h>
using namespace std;
long long n,sum;
const long long N=100010;
long long a[N],b[N];

int main()
{
	//	freopen(".in","r",stdin);
	//	freopen(".out","w",stdout);
	std::ios::sync_with_stdio(false);
	cin.tie(0),cout.tie(0);
	cin >> n;
	for(long long i=1;i<=n;i++)
	{
		cin >> a[i];
		cout << sum << endl;
		while(sum>0 && b[sum]<a[i])
		{
			sum--;
		}
		b[++sum]=a[i];
	}
	return 0;
}
``````

---

### 题解 8：AT_donuts_2015_3 题解

- 作者：cppcppcpp3（UID 722253）
- 发布时间：2024-02-11 23:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/74fvyz4u

[Link](https://atcoder.jp/contests/donuts-2015/tasks/donuts_2015_3)

考虑每个人对其身后的人的贡献，记 $r_i$ 为满足 $H_i=\max_{k=i}^j H_k$ 的最大的 $j$，则第 $i$ 个人对区间 $[i+1,r_i+1]$ 的人有 $1$ 的贡献，差分一下。$r_i$ 可以单调栈或悬线法求。$O(n)$。

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+5;

int n,a[N],r[N],d[N];

signed main(){
	scanf("%d",&n);
	for(int i=1;i<=n;++i) scanf("%d",&a[i]);
	for(int i=n;i;--i){
		r[i]=i;
		while(r[i]<n && a[i]>=a[r[i]+1]) r[i]=r[r[i]+1];
		++d[i+1],--d[r[i]+2];
	}
	for(int i=1;i<=n;++i) printf("%d\n",d[i]+=d[i-1]);
	return 0;
}
```

---

### 题解 9：AT_donuts_2015_3题解

- 作者：TankYu（UID 408071）
- 发布时间：2023-04-09 16:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/06bddroj

比较套路。

令 $r_i$ 表示在第 $i$ 个人后第一个比他高的人的编号。

那么对于任意一个人 $i$，会对第 $i + 1$ 到第 $r_i$ 个人的不安度造成 $1$ 的贡献。原因是对于第 $j(j > r_i)$ 个人，他会被第 $r_i$ 个人挡住而看不到第 $i$ 个人。

注意如果第 $i$ 个人比后面的人都高，那么 $r_i = n$，他对他后面的人都造成贡献。

这个 $r_i$ 可以单调栈做，再做个差分求贡献即可。

时间复杂度 $O(n)$。

```cpp
#include <stack>
#include <iostream>
using namespace std;

int a[100010], r[100010], sum[100010];

int main()
{
	int n;
	cin >> n;
	for (int i = 1; i <= n; i++)
	{
		cin >> a[i];
	}
	stack <int> s;//单调栈
	for (int i = n; i >= 1; i--)
	{
		while (!s.empty() && a[s.top()] < a[i])
		{
			s.pop();
		}
		if (s.empty())//特判一下
		{
			r[i] = n;
		}
		else
		{
			r[i] = s.top();
		}
		s.push(i);
	}
	for (int i = 1; i <= n; i++)//差分，注意第i个人不会被贡献（他看不到自己）
	{
		sum[i + 1]++;
		sum[r[i] + 1]--;
	}
	for (int i = 1; i <= n; i++)
	{
		sum[i] += sum[i - 1];
	}
	for (int i = 1; i <= n; i++)
	{
		cout << sum[i] << '\n';
	}
	return 0;
}

```

---

