# AT_joigsc2022_c チーム戦 (Team Contest)

- 难度：提高+/省选−（difficulty=5）
- 标签：2022, JOISC/JOIST（日本）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_joigsc2022_c

## 题目背景

JOI 大学有 $N$ 只海狸，他们都参与竞技编程。每只海狸有三项能力值：思考值，行动值和运气值。如果一个能力值很大，意味着他这项能力比较强大。对于第 $i~(i\in[1,N])$ 只海狸，他的思考值为 $X_i$，行动值为 $Y_i$，运气值为 $Z_i$。

今年 JOI 大学的海狸们将参与一场团体竞技编程，一支队伍由三名队员组成。Bitaro 是 JOI 大学的教练，由于团队合作很重要，Bitaro 决定从 $N$ 只海狸中选出三只海狸组成队伍，这三只海狸要满足以下条件：

**条件**：每个成员都有自己的优势，这意味着每个成员都有一项能力值严格大于其他两人的对应能力值。

## 题目描述

在所有符合条件的组队中，Bitaro 想要选一个总能力最强的队伍，一个队伍的总能力定义为：三人最大思考值，三人最大行动值和三人最大运气值之和。

请你求出，是否存在一个符合条件的组队，如果是，计算队伍总能力可能的最大值。

## 输入格式

第一行一个整数 $N$ 表示海狸数。

接下来 $N$ 行每行三个整数 $X_i,Y_i,Z_i$ 表示海狸的各项能力值。

## 输出格式

一行一个整数，如果不存在符合条件的组队，输出 `-1`，否则输出队伍总能力的最大值。

## 样例

### 样例输入 #1

```text
5
3 1 4
2 3 1
1 5 5
4 4 2
5 2 3
```

### 样例输出 #1

```text
13
```

### 样例输入 #2

```text
8
1 1 1
1 1 5
1 5 1
5 1 1
1 5 5
5 1 5
5 5 1
5 5 5
```

### 样例输出 #2

```text
15
```

### 样例输入 #3

```text
4
1 2 3
1 2 3
1 2 3
1 2 3
```

### 样例输出 #3

```text
-1
```

## 提示

### 样例解释 #1
由海狸 $1,4,5$ 组成的队伍符合条件，因为：
1. 海狸 $1$ 的优势是运气。
2. 海狸 $4$ 的优势是行动。
3. 海狸 $5$ 的优势是思考。

总能力值为：$5+4+4=13$。

可以证明这是符合条件的组队中，总能力值最高的队伍。

注意如果选择海狸 $1,3,5$，总能力值将达到 $15$，但是这会导致海狸 $1$ 没有特长。

这组样例满足所有子任务的限制。

### 样例解释 #2
最优组队为：海狸 $2,3,4$。

这组样例满足所有子任务的限制。

### 样例解释 #3
任何组队方式都会导致队员没有特长，不存在符合条件的组队。

这组样例满足所有子任务的限制。

### 数据范围与提示
对于所有数据，满足：

- $3\leq N\leq 150000$。
- $1\leq X_i,Y_i,Z_i\leq 10^8$ $(1\leq i\leq N)$。

详细子任务附加限制及分值如下表所示：

|子任务编号|附加限制|分值|
|:-:|:-:|:-:|
|$1$|$N\leq 300$|$8$|
|$2$|$N\leq 4000$|$29$|
|$3$|$X_i,Y_i,Z_i\leq 5$ $(i\in[1,N])$|$9$|
|$4$|$X_i,Y_i,Z_i\leq 20$ $(i\in[1,N])$|$9$|
|$5$|$X_i,Y_i,Z_i\leq 300$ $(i\in[1,N])$|$9$|
|$6$|$X_i,Y_i,Z_i\leq 4000$ $(i\in[1,N])$|$9$|
|$7$|无附加限制|$27$|

## 题解（共 11 篇，已抓取 11 篇）

### 题解 1：the TJ of AT_joigsc2022_c

- 作者：quanguanyu（UID 1181989）
- 发布时间：2025-05-20 16:43
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/fgntalgn

## 思路


根据此题，不难想到是通过模拟来得到最大的值。

由于具有单调性，仔细一想，也不难想到可以用优先队列来维护最大值并模拟出合法的最大值。

那么什么时候它不合法呢？

如果，有一个人，任意两个值都是最大值，那么我们并不会选他。

比如说第一个人思考值和行动值都是最好的，我们不能用他，因为每个技能最好的只能有 1 个人。

如果，有一个人他思考值是最好的，但他的行动值与现在行动值最大值一样，我们也不会选他。

还有就是我们要拿一个 vis 来标记那些我们是不要的。

---

## code

```cpp
#include <bits/stdc++.h>
#define int long long
using namespace std;
int n,a[150010],b[150010],c[150010];
struct node{
	int d,id;
	bool operator < (const node&other) const {
		return d<other.d;
	}
};
priority_queue<node>x,y,z;
int read(){
	char ch=getchar();
	int x=0;
	while(ch<'0'||ch>'9')ch=getchar();
	while(ch>='0'&&ch<='9'){
		x=(x<<1)+(x<<3)+(ch^48);
		ch=getchar();
	}
	return x;
}
bool vis[150010];
signed main() {
	n=read();
	for(int i=1;i<=n;i++){
		a[i]=read(),b[i]=read(),c[i]=read();
		x.push((node){a[i],i});
		y.push((node){b[i],i});
		z.push((node){c[i],i});
	}
	while(x.size()>=3&&y.size()>=3&&z.size()>=3){//当人数不大于三人时，不合法
		node xx=x.top(),yy=y.top(),zz=z.top();
		if(vis[xx.id]){
			x.pop();
			continue;
		}
		if(vis[yy.id]){
			y.pop();
			continue;
		}
		if(vis[zz.id]){
			z.pop();
			continue;
		}
		if(xx.d==a[yy.id]){
			y.pop();
			vis[yy.id]=1;
			continue;
		}
		if(xx.d==a[zz.id]){
			z.pop();
			vis[zz.id]=1;
			continue;
		}
		if(yy.d==b[xx.id]){
			x.pop();
			vis[xx.id]=1;
			continue;
		}
		if(yy.d==b[zz.id]){
			z.pop();
			vis[zz.id]=1;
			continue;
		}
		if(zz.d==c[xx.id]){
			x.pop();
			vis[xx.id]=1;
			continue;
		}
		if(zz.d==c[yy.id]){
			y.pop();
			vis[yy.id]=1;
			continue;
		}
		cout<<xx.d+yy.d+zz.d;
		return 0;
	}
	cout<<-1;
	return 0;
}
```

---

### 题解 2：题解：AT_joigsc2022_c チーム戦 (Team Contest)

- 作者：2huk（UID 748509）
- 发布时间：2025-10-15 10:44
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/d71gzufu

如果存在一个人，三项指标中有至少两项是最强的，那他一定不会选。

模拟这个过程，每次把不合法的人去掉。最后对于每个指标，选一个最强的人即可。显然这样选的三个人合法。

咋模拟呢？用三个堆，每次找到这个指标中最强的人，不合法就在三个堆中都删掉。

为了方便实现用 set 代替堆。

```cpp line-numbers
#include <bits/stdc++.h>

using namespace std;

const int N = 1.5e5 + 10;

struct Tuple {
	int a, b, c;
	
	bool operator <(const Tuple &h) const {
		return make_tuple(-a, b, c) < make_tuple(-h.a, h.b, h.c);
	}
};

int n;
multiset<Tuple> A, B, C;

signed main() {
	cin >> n;
	for (int i = 1; i <= n; ++ i ) {
		int x, y, z;
		cin >> x >> y >> z;
		A.insert({x, y, z});
		B.insert({y, x, z});
		C.insert({z, x, y});
	}
	
	for (int i = 0; i < n; ++ i ) { 
		if (A.size()) {
			auto t = *A.begin();
			int x = t.a, y = t.b, z = t.c;
			
			if (y == (*B.begin()).a || z == (*C.begin()).a) {
				A.erase({x, y, z});
				B.erase({y, x, z});
				C.erase({z, x, y});
			}
		}
		
		if (B.size()) {
			auto t = *B.begin();
			int y = t.a, x = t.b, z = t.c;
			
			if (x == (*A.begin()).a || z == (*C.begin()).a) {
				A.erase({x, y, z});
				B.erase({y, x, z});
				C.erase({z, x, y});
			}
		}
		
		if (C.size()) {
			auto t = *C.begin();
			int z = t.a, x = t.b, y = t.c;
			
			if (x == (*A.begin()).a || y == (*B.begin()).a) {
				A.erase({x, y, z});
				B.erase({y, x, z});
				C.erase({z, x, y});
			}
		}
	}
	
	if (A.empty()) cout << -1;
	else {
		cout << (*A.begin()).a + (*B.begin()).a + (*C.begin()).a;
	}
	
	return 0;
}
```

---

### 题解 3：题解：AT_joigsc2022_c チーム戦 (Team Contest)

- 作者：pyz51（UID 1188369）
- 发布时间：2026-07-11 08:48
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/efhpz11k

[题目传送门](https://www.luogu.com.cn/problem/AT_joigsc2022_c)

[P9525（双倍经验）](https://www.luogu.com.cn/problem/P9525)

[Atcoder](https://atcoder.jp/contests/joigsc2022/tasks/joigsc2022_c)

[AC 记录](https://atcoder.jp/contests/joigsc2022/submissions/77329385)

# 题意简述

给定 $n$ 个三元组 $( X_i , Y_i , Z_i)$，要求选择其中的三个（$a$，$b$，$c$），使得 ${\max(X_a,X_b,X_c)+\max(Y_a,Y_b,Y_c)+\max(Z_a,Z_b,Z_c)}$ 最大。其中 $a$、$b$、$c$ 每个三元组中都必须有一个数严格大于其它的两个。

# 题解

先考虑“必须有一个数严格大于其它的两个”的要求，可以得到有一个三元组有两个数都是最大的是一定不能选的，可以直接删掉，我们考虑如何删掉这样的数。

首先选出有一个最大的，可以开三个优先队列分别存 $X$，$Y$，$Z$，这个时候如果两个最大值属于同一个三元组，那么这个三元组就要被删除。

然而题目要求是严格大于，可能有很多最大值。解决方案也不麻烦。用 $X$ 和 $Y$ 举例，假设 $X$ 的最大值属于三元组 $a$，$Y$ 的最大值属于三元组 $b$，如果 $X_a=X_b$，就说明 $b$ 的 $X$ 和 $Y$ 都是最大值，就要删除 $b$。

但是还有问题，$X_b$ 并不一定在优先队列 $X$ 的顶部，这时可以延迟删除，先标记 $b$，再等 $X_b$ 跑到顶部，再删掉。

这个时候所有的数都至多有一个数最大，接下来直接把最大的三个值取出相加即可，显然满足题目条件且最大。

# AC Code

```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e6+5;
const int M=2e5+5;
const int inf=2147483647;
const long long lof=9223372036854775807;
#define ll long long
#define bug cout<<"...here..."<<endl;
#define mem(a,b) memset(a,b,sizeof a)
#define CLOSE ios::sync_with_stdio(false);cin.tie(0);cout.tie(0);
#define F first
#define S second
#define lowbit(x) (x&-x)
inline ll read(){
    ll x=0,f=1;
    char ch=getchar();
    while(ch<'0'||ch>'9'){
        if(ch=='-') f=-1;
        ch=getchar();
    }
    while(ch>='0'&&ch<='9'){
        x=(x<<1)+(x<<3)+(ch^48);
        ch=getchar();
    }
    return x*f;
}
int Stack[105];
inline void print(ll x){
    int cnt=0;
    if(x<0) putchar('-'),x=-x;
    while(x){
        Stack[++cnt]=x%10;
        x/=10;
    }
    while(cnt--) putchar((char)Stack[cnt+1]+'0');
    return;
}
int n,f[N];
struct node{
    int x,y,z,id;
}a[N];
priority_queue<pair<int,int> > qx,qy,qz;
int main(){
    CLOSE
    cin>>n;
    for(int i=1;i<=n;i++){
        cin>>a[i].x>>a[i].y>>a[i].z;
        a[i].id=i;
        qx.push({a[i].x,i});
        qy.push({a[i].y,i});
        qz.push({a[i].z,i});
    }
    while(!qx.empty()&&!qy.empty()&&!qz.empty()){
        int x=qx.top().S,y=qy.top().S,z=qz.top().S;
        //延迟删除
        if(f[x]){
            qx.pop();
            continue;
        }
        if(f[y]){
            qy.pop();
            continue;
        }
        if(f[z]){
            qz.pop();
            continue;
        }
        //讨论是否有多个最大值
        if(a[x].y==a[y].y){
            f[x]=1;
        }
        else if(a[y].x==a[x].x){
            f[y]=1;
        }
        else if(a[x].x==a[z].x){
            f[z]=1;
        }
        else if(a[y].y==a[z].y){
            f[z]=1;
        }
        else if(a[z].z==a[x].z){
            f[x]=1;
        }
        else if(a[z].z==a[y].z){
            f[y]=1;
        }
        else{
        //删完了
            cout<<a[x].x+a[y].y+a[z].z;
            return 0;
        }
    }
    //没有答案
    cout<<-1;
    return 0;
}
```

---

### 题解 4：AT_joigsc2022_c チーム戦 (Team Contest)

- 作者：内拉组里（UID 499089）
- 发布时间：2026-10-25 14:26
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/yn5vylii

一道有点 **Ad-hoc** 的贪心，性质主要从暴力里找。

# Subtask 1

直接暴力枚举所有组队方案，然后按照题意判断一下。

这个部分分是用来理解题意的。

## Analyses：

> 总时间复杂度 $ \Theta (N^3) $。
>
> 总空间复杂度 $ \Theta (N) $。

***

# Subtask 2

在 **Subtask 1** 的基础上优化。

这个数据范围很显然需要 $ \Theta (N^2) $ 的时间复杂度，那就需要优化掉一维枚举。

不难想到可以只枚举 $ X_i $ 和 $ Y_i $ 最大的海狸，然后把 $ Z_i $ 降序排序，找到第一个合法进行统计即可。

但这样还是 $ \Theta (N^3) $ 的，所以还需要继续优化。

既然 $ Z_i $ 都降序排序了，那就把 $ X_i $ 和 $ Y_i $ 也降序排序，依次枚举。

如此一来，$ Z_i $ 的约束条件就可以转化为排名的比较。

也就是说，对于一组 $ (X_i,Y_j,Z_k) $，$ Z_k $ 对应的 $ X $ 和 $ Y $ 应该分别在 $ X_i $ 和 $ Y_j $ 后面。

那么随着 $ i $ 和 $ j $ 的增加，$ k $ 也是单调不减的，故可以用类似双指针维护最优的 $ k $。

因为还存在与 $ X_i $ 或 $ Y_j $ 相同的数，这里不能简单地只比较排名，所以可以用两个 **vis** 数组分别对 $ X_i $ 和 $ Y_j $ 进行标记。

每当遍历到一个新的 $ X_i $ 或 $ Y_j $ 时，就把后面一连串数值相同的海狸全都标记了。

这样 $ Z_k $ 的指针只需要维护第一个没被标记的位置即可。

## Analyses：

> 总时间复杂度 $ \Theta (N^2) $。
>
> 总空间复杂度 $ \Theta (N) $。

***

# Fullmark

满分需要归纳出一个贪心的策略。

首先一个很显然的结论：如果三种能力值的绝对最大值是三只不同的海狸，那答案一定是三个最大值之和。

其次需要考虑的就是出现了一只海狸占据了两个最大值的情况。

那么这只海狸不可能参与最终方案的构建。

:::info[简要证明一下]

运用反证法。

假设海狸 $ i $ 满足 $ X_i $ 和 $ Y_i $ 都是相应的最大值之一，而最终的的方案是 $ (X_i,Y_j,Z_k) $。

由于 $ Y_i $ 是最大值，不可能有 $ Y_j \gt Y_i $，故一定不满足题意。

证毕。

:::

于是直接把这只海狸标记删除即可。

剩下的又回到了结构相同，规模更小的子问题，一样的策略解决即可。

最终如果可用的海狸不足 $ 3 $ 只就输出无解。

## Analyses：

> 总时间复杂度 $ \Theta (N) $。
>
> 总空间复杂度 $ \Theta (N) $。

:::success[Code]

这里的满分代码用可删堆模拟删除的过程，因此时间复杂度会多一个 $ \log $。

```cpp
/* reference : @Luogu.sto_5k_orz (675466) */
/* construct : OCT 24-25'26 */
#include	<algorithm>
#include	<iostream>
#include	<cstring>
#include	<queue>
#include	<set>
using namespace std;
using pii = pair<int,int>;
constexpr int maxn = 1.5e5+4;

namespace Subtask1
{
	int n;
	int x[maxn];
	int y[maxn];
	int z[maxn];
	
	signed main (void)
	{
		cin >> n;
		for (int i = 1; i <= n; i++)
			cin >> x[i] >> y[i] >> z[i];
		int ans = -1;
		for (int i = 1; i <= n; i++)
		{
			for (int j = 1; j <= n; j++)
			{
				for (int k = 1; k <= n; k++)
				{
					if (x[i] > max (x[j], x[k]) && y[j] > max (y[i], y[k]) && z[k] > max (z[i], z[j]))
						ans = max (ans, x[i] + y[j] + z[k]);
				}
			}
		}
		cout << ans << endl;
		return 0;
	}
}

namespace Subtask2
{
	int n;
	pii a[maxn];
	pii b[maxn];
	pii c[maxn];
	int x[maxn];
	int y[maxn];
	int z[maxn];
	int visx[maxn];
	int visy[maxn];
	
	signed main (void)
	{
		cin >> n;
		for (int i = 1; i <= n; i++)
		{
			cin >> x[i] >> y[i] >> z[i];
			a[i] = pii (x[i], i);
			b[i] = pii (y[i], i);
			c[i] = pii (z[i], i);
		}
		sort (a + 1, a + n + 1, greater<>());
		sort (b + 1, b + n + 1, greater<>());
		sort (c + 1, c + n + 1, greater<>());
		int ans = -1;
		for (int i = 1; i <= n; i++)
		{
			int now = 1;
			visx[a[i].second] = 1;
			for (int j = i + 1; j <= n && a[j].first == a[j - 1].first; j++)
				visx[a[j].second] = 1;
			for (int j = 1; j <= n && b[j].first > y[a[i].second]; j++) if (!visx[b[j].second])
			{
				visy[b[j].second] = 1;
				for (int k = j + 1; k <= n && b[k].first == b[k - 1].first; k++)
					visy[b[k].second] = 1;
				while (now <= n && (visx[c[now].second] || visy[c[now].second]))
					now++;
				if (now <= n && z[c[now].second] > z[a[i].second] && z[c[now].second] > z[b[j].second])
					ans = max (ans, a[i].first + b[j].first + c[now].first);
			}
			memset (visy, 0, (n + 1) * sizeof (int));
		}
		cout << ans << endl;
		return 0;
	}
}

namespace Fullmark
{
	int n;
	int x[maxn];
	int y[maxn];
	int z[maxn];
	struct Q
	{
		priority_queue<pii> q1, q2;
		void emplace (int x, int y)
		{
			q1.emplace(x, y);
		}
		void pop (int x, int y)
		{
			q2.emplace(x, y);
		}
		pii top (void)
		{
			while (!q1.empty() && !q2.empty() && q1.top().second == q2.top().second)
			{
				q1.pop();
				q2.pop();
			}
			return q1.top();
		}
		int empty (void)
		{
			return q1.size() == q2.size();
		}
	}
	qx, qy, qz;
	
	signed main (void)
	{
		cin >> n;
		for (int i = 1; i <= n; i++)
		{
			cin >> x[i] >> y[i] >> z[i];
			qx.emplace(x[i], i);
			qy.emplace(y[i], i);
			qz.emplace(z[i], i);
		}
		while (!qx.empty() && !qy.empty() && !qz.empty())
		{
			int a = qx.top().second;
			int b = qy.top().second;
			int c = qz.top().second;
			set<int> del;
			if (y[a] == y[b] || z[a] == z[c])
				del.emplace(a);
			if (x[a] == x[b] || z[b] == z[c])
				del.emplace(b);
			if (x[a] == x[c] || y[b] == y[c])
				del.emplace(c);
			if (del.empty())
			{
				cout << qx.top().first + qy.top().first + qz.top().first << endl;
				return 0;
			}
			for (auto i : del)
			{
				qx.pop(x[i], i);
				qy.pop(y[i], i);
				qz.pop(z[i], i);
			}
		}
		puts ("-1");
		return 0;
	}
}

signed main (void)
{
	return Fullmark::main ();
}

/*
3
2 4 1
4 3 1
3 2 1

ans : -1
*/
```

:::

---

### 题解 5：AT_joigsc2022_c チーム戦 (Team Contest) 题解

- 作者：yr409892525（UID 1094030）
- 发布时间：2024-11-09 09:08
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/8vurelea

## [チーム戦 (Team Contest)](https://www.luogu.com.cn/problem/AT_joigsc2022_c)  

我们首先使用优先队列，将所有人中能力中最大的 $x,y,z$ 找出来，因为其中一个人，它必是那一项的第一，但题目中说要严格大于，就只要找到一对满足条件的数，就输出和。  
### 条件
- 如果这个人在之前就被排除，就不行，使用 $vis$ 数组标记。
- 如果自己的特长和其余两个人的这一项相等，就不行，标记 $vis$。
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=1500005;
int n;
int x[N];
int y[N];
int z[N];
struct code{
	int k,id;
	bool operator <(const code &x) const{
		return k<x.k;
	}
};
priority_queue<code> px,py,pz;
bool v[N];
signed main(){
	ios::sync_with_stdio(false);
	cin.tie(0);cout.tie(0);
	cin>>n;
	for(int i=1;i<=n;i++){
		cin>>x[i]>>y[i]>>z[i];
		px.push({x[i],i});
		py.push({y[i],i});
		pz.push({z[i],i});
	}
	while(!px.empty() && !py.empty() && !pz.empty()){
		code a=px.top();
		code b=py.top();
		code c=pz.top();
		if(v[a.id]){ //a.id 项之前有没有被排除
			px.pop();
			continue;
		}
		if(v[b.id]){ //b.id 项之前有没有被排除
			py.pop();
			continue;
		}
		if(v[c.id]){ //c.id 项之前有没有被排除
			pz.pop();
			continue;
		}
		if(x[b.id]==a.k){  //b是否和a相同
			v[b.id]=1;
			py.pop();
			continue;
		}
		if(x[c.id]==a.k){  //c是否和a相同
			v[c.id]=1;
			pz.pop();
			continue;
		}
		if(y[a.id]==b.k){  //a是否和b相同
			v[a.id]=1;
			px.pop();
			continue;
		}
		if(y[c.id]==b.k){  //c是否和b相同
			v[c.id]=1;
			pz.pop();
			continue;
		}
		if(z[a.id]==c.k){  //a是否和c相同
			v[a.id]=1;
			px.pop();
			continue;
		}
		if(z[b.id]==c.k){  //b是否和c相同
			v[b.id]=1;
			py.pop();
			continue;
		}
		cout<<a.k+b.k+c.k<<"\n";
		return 0;
	}
	cout<<-1<<"\n";
	return 0;
}
```

---

### 题解 6：题解：AT_joigsc2022_c チーム戦 (Team Contest)

- 作者：Rocketcar（UID 1449703）
- 发布时间：2024-10-09 18:42
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/rsyrtibn

### [题目传送门](https://www.luogu.com.cn/problem/AT_joigsc2022_c)
### 思路
考虑贪心。对于每项属性，我们都希望取到最大值，但如果选出的一只海狸有两项或三项属性优势那此方案必定不满足要求。

维护三个优先队列分别维护思考值，行动值和运气值的动态最大值，然后判断是否有选出一只海狸有两项或三项属性优势，若有就标记上并重新选新的最大值，最后把三个值加起来就愉快通过啦！

### 代码：
```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
struct node
{
	int val,id;
	bool operator < (const node&D) const 
	{
		return val < D.val;
	}
};
const int N = 1e6 + 1;
int a[N], b[N], c[N];
priority_queue<node> pa, pb, pc;
bool vis[N];
int n;
signed main()
{
	cin >> n;
	for (int i = 1;i <= n;i ++)
	{
		cin >> a[i] >> b[i] >> c[i];
		pa.push( node{a[i], i});
		pb.push( node{b[i], i});
		pc.push( node{c[i], i});
	}
	while (!pa.empty() && !pb.empty() && !pc.empty())
	{
		node aa = pa.top(), bb = pb.top(), cc = pc.top();
		if (vis[aa.id] == true)
		{
			pa.pop();
			continue;
		}
		if (vis[bb.id] == true)
		{
			pb.pop();
			continue;
		}
		if  (vis[cc.id] == true)
		{
			pc.pop();
			continue;
		}
		if (a[bb.id] == aa.val)
		{
			vis[bb.id] = true;
			pb.pop();
			continue;
		}
		if (a[cc.id] == aa.val)
		{
			vis[cc.id] = true;
			pc.pop();
			continue;
		}
		if (b[aa.id] == bb.val)
		{
			vis[aa.id] = true;
			pa.pop();
			continue;
		}
		if (b[cc.id] == bb.val)
		{
			vis[cc.id] = true;
			pc.pop();
			continue;
		}
		if (a[bb.id] == aa.val)
		{
			vis[bb.id] = true;
			pb.pop();
			continue;
		}
		if (c[bb.id] == cc.val)
		{
			vis[bb.id] = true;
			pb.pop();
			continue;
		}
		if (c[aa.id] == cc.val)
		{
			vis[aa.id] = true;
			pa.pop();
			continue;
		}
		cout << aa.val + bb.val + cc.val << endl;
		return 0;
	}
	cout << -1 << endl;
	return 0;
}
```

---

### 题解 7：题解：AT_joigsc2022_c チーム戦 (Team Contest)

- 作者：Slclcc（UID 736496）
- 发布时间：2024-08-13 10:50
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/3dv5prrl

## 思路  
一道贪心题。  

我们可以定义一个结构体，存能力值和下标。  

并定义三个优先队列，分别存三个的能力值和当前下标。  

判断以下两点：
- 是否已经在别的优先队列中将队顶下标的元素弹出，也就是之前该下标的元素判断不合法；
- 该元素所在的下标是否在两个队顶出现，如果是，则代表不是每个成员都有一项能力值严格大于其他两人的对应能力值，将队顶元素弹出。

如果某一次循环中，条件全部避开，也就是全部合法，就输出并结束程序。  

如果没有输出，就是不存在符合条件的组队，输出 `-1`。  

注意需要重载运算符，让优先队列中取出的为结构体的值最大。  

## 代码
```c++
#include <bits/stdc++.h>
using namespace std;

const int N = 150005;
int a[N];
int b[N];
int c[N];
bool vis[N];
int n;
 
struct node
{
	int val, id;
	bool operator < (const node & x) const
	{
		return val < x.val;
	}
};
priority_queue<node> QA, QB, QC;

signed main()
{
	cin >> n;
	for (int i = 1; i <= n; i ++)
	{
		cin >> a[i] >> b[i] >> c[i];
		QA.push({a[i], i});
		QB.push({b[i], i});
		QC.push({c[i], i});
	}
	while (!QA.empty() and !QB.empty() and !QC.empty())
	{
		node A = QA.top();
		node B = QB.top();
		node C = QC.top();
		if (vis[A.id])
		{
			QA.pop();
			continue;
		}
		if (vis[B.id])
		{
			QB.pop();
			continue;
		}
		if (vis[C.id])
		{
			QC.pop();
			continue;
		}
		if (a[B.id] == A.val)
		{
			vis[B.id] = 1;
			QB.pop();
			continue;
		}
		if (a[C.id] == A.val)
		{
			vis[C.id] = 1;
			QC.pop();
			continue;
		}
		if (b[A.id] == B.val)
		{
			vis[A.id] = 1;
			QA.pop();
			continue;
		}
		if (b[C.id] == B.val)
		{
			vis[C.id] = 1;
			QC.pop();
			continue;
		}
		if (c[B.id] == C.val)
		{
			vis[B.id] = 1;
			QB.pop();
			continue;
		}
		if (c[A.id] == C.val)
		{
			vis[A.id] = 1;
			QA.pop();
			continue;
		}
		cout << A.val + B.val + C.val << endl;
		return 0;
	}
	cout << -1 << endl;
	return 0;
} 
```

---

### 题解 8：题解：AT_joigsc2022_c チーム戦 (Team Contest)

- 作者：scguo（UID 931664）
- 发布时间：2024-08-05 13:15
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/37o3dr23

# 题解：[チーム戦 (Team Contest)](https://www.luogu.com.cn/problem/AT_joigsc2022_c)

## 思路

我们这题直接贪心即可。

首先我们写一个结构体，一个存能力值（不管它是哪个），一个存位置，然后写一个重载运算符，维护优先队列中取出的为结构体的值最大。

然后我们就将三个能力值分别丢进三个优先队列里面，记得把下表也丢进去。

循环的时候只要三个优先队列里面都有值，就可以继续，否则停止。

我们分别取出三个队列的顶部结构体，如果这种能力已经出现过了，直接将这个顶部删除，然后循环下一个。

对于其他的不可行情况，就是这个能力的值已经有别的海狸有过了，那么，我们也把这个顶部删除，循环下一个。

如果所有的不可行情况都通过了，也就是当前方案可行，直接输出三个顶部的和，然后退出程序。

对于无解情况，一定没有退出过程序，那么，我们在循环外面再输出$-1$。

## Code:


```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
struct no{
	int val,id;
	bool operator <(const no &D) const 
	{
		return val<D.val;
	}
};
int a[1000005],b[1000005],c[1000005];
priority_queue<no> pa,pb,pc;
bool vis[1000005];
int n;
signed main()
{
	cin>>n;
	for(int i=1;i<=n;++i)
	{
		cin>>a[i]>>b[i]>>c[i];
		pa.push(no{a[i],i});
		pb.push(no{b[i],i});
		pc.push(no{c[i],i});
	}
	while(!pa.empty()&&!pb.empty()&&!pc.empty())
	{
		no aa=pa.top(),bb=pb.top(),cc=pc.top();
		if(vis[aa.id]==1)
		{
			pa.pop();
			continue;
		}
		if(vis[bb.id]==1)
		{
			pb.pop();
			continue;
		}
		if(vis[cc.id]==1)
		{
			pc.pop();
			continue;
		}
		if(a[bb.id]==aa.val)
		{
			vis[bb.id]=1;
			pb.pop();
			continue;
		}
		if(a[cc.id]==aa.val)
		{
			vis[cc.id]=1;
			pc.pop();
			continue;
		}
		if(b[aa.id]==bb.val)
		{
			vis[aa.id]=1;
			pa.pop();
			continue;
		}
		if(b[cc.id]==bb.val)
		{
			vis[cc.id]=1;
			pc.pop();
			continue;
		}
		if(a[bb.id]==aa.val)
		{
			vis[bb.id]=1;
			pb.pop();
			continue;
		}
		if(c[bb.id]==cc.val)
		{
			vis[bb.id]=1;
			pb.pop();
			continue;
		}
		if(c[aa.id]==cc.val)
		{
			vis[aa.id]=1;
			pa.pop();
			continue;
		}
		cout<<aa.val+bb.val+cc.val;
		return 0;
	}
	cout<<-1;
	return 0;
}
```

---

### 题解 9：AT_joigsc2022_c チーム戦 (Team Contest) 题解

- 作者：FReQuenter（UID 527598）
- 发布时间：2023-08-20 16:45
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/6uxin1d6

# 题意~~简述~~

## 题目背景

JOISC 2022 D2T3

## 题目描述

JOI 大学有 $N$ 只海狸，他们都参与竞技编程。每只海狸有三项能力值：思考值，行动值和运气值。如果一个能力值很大，意味着他这项能力比较强大。对于第 $i~(i\in[1,N])$ 只海狸，他的思考值为 $X_i$，行动值为 $Y_i$，运气值为 $Z_i$。

今年 JOI 大学的海狸们将参与一场团体竞技编程，一支队伍由三名队员组成。Bitaro 是 JOI 大学的教练，由于团队合作很重要，Bitaro 决定从 $N$ 只海狸中选出三只海狸组成队伍，这三只海狸要满足以下条件：

**条件**：每个成员都有自己的优势，这意味着每个成员都有一项能力值严格大于其他两人的对应能力值。

在所有符合条件的组队中，Bitaro 想要选一个总能力最强的队伍，一个队伍的总能力定义为：三人最大思考值，三人最大行动值和三人最大运气值之和。

请你求出，是否存在一个符合条件的组队，如果是，计算队伍总能力可能的最大值。

## 输入格式

第一行一个整数 $N$ 表示海狸数。

接下来 $N$ 行每行三个整数 $X_i,Y_i,Z_i$ 表示海狸的各项能力值。

## 输出格式

一行一个整数，如果不存在符合条件的组队，输出 `-1`，否则输出队伍总能力的最大值。

## 样例 #1

### 样例输入 #1

```
5
3 1 4
2 3 1
1 5 5
4 4 2
5 2 3
```

### 样例输出 #1

```
13
```

## 样例 #2

### 样例输入 #2

```
8
1 1 1
1 1 5
1 5 1
5 1 1
1 5 5
5 1 5
5 5 1
5 5 5
```

### 样例输出 #2

```
15
```

## 样例 #3

### 样例输入 #3

```
4
1 2 3
1 2 3
1 2 3
1 2 3
```

### 样例输出 #3

```
-1
```

## 提示

**【样例解释 #1】**

由海狸 $1,4,5$ 组成的队伍符合条件，因为：

1. 海狸 $1$ 的优势是运气。
2. 海狸 $4$ 的优势是行动。
3. 海狸 $5$ 的优势是思考。

总能力值为：$5+4+4=13$。

可以证明这是符合条件的组队中，总能力值最高的队伍。

注意如果选择海狸 $1,3,5$，总能力值将达到 $15$，但是这会导致海狸 $1$ 没有特长。

这组样例满足所有子任务的限制。

**【样例解释 #2】**

最优组队为：海狸 $2,3,4$。

这组样例满足所有子任务的限制。

**【样例解释 #3】**

任何组队方式都会导致队员没有特长，不存在符合条件的组队。

这组样例满足所有子任务的限制。

**【数据范围】**

对于所有数据，满足：

- $3\leq N\leq 150000$。
- $1\leq X_i,Y_i,Z_i\leq 10^8$ $(1\leq i\leq N)$。

详细子任务附加限制及分值如下表所示：

|子任务编号|附加限制|分值|
|:-:|:-:|:-:|
|$1$|$N\leq 300$|$8$|
|$2$|$N\leq 4000$|$29$|
|$3$|$X_i,Y_i,Z_i\leq 5$ $(i\in[1,N])$|$9$|
|$4$|$X_i,Y_i,Z_i\leq 20$ $(i\in[1,N])$|$9$|
|$5$|$X_i,Y_i,Z_i\leq 300$ $(i\in[1,N])$|$9$|
|$6$|$X_i,Y_i,Z_i\leq 4000$ $(i\in[1,N])$|$9$|
|$7$|无附加限制|$27$|

[双倍经验](https://www.luogu.com.cn/problem/P9525)~~双倍题解~~

考虑贪心。

先抛结论：如果一个人的其中两种能力值为剩余所有人中该能力值的最大值，那么这个人一定不能被选择。

证明很简单：如果这个人被选上了，那么他的两（三）种能力值都是最大的，不符合题意。

所以每次只要删除对于当前最大值不合法的人之后更新最大值，随后持续这个过程直到没有修改为止。

关于具体实现：使用 set/map/堆等记录对于当前这种能力值的最大的人然后判断是否合法即可。复杂度 $O(n \log n)$。

其实也可以用哈希+计数排序把复杂度降到 $O(n)$。

用大型数据结构（cdq分治+大分讨+维护序列的数据结构）也可做。

放一下贪心的代码：

```cpp
#include<bits/stdc++.h>
#define fi first
#define se second
using namespace std;
int n,a[150005][3];
set<pair<int,int>,greater<pair<int,int>>> v[3];
signed main(){
	cin>>n;
	for(int i=1;i<=n;i++){
		for(int j=0;j<3;j++){
			cin>>a[i][j];
			v[j].insert({a[i][j],i});
		}
	}
	while(n--){
		int pos=0,f=0;
		for(int i=0;i<3;i++){
			int tmp=v[i].begin()->se,cnt=0;
			for(int j=0;j<3;j++){
				if(a[tmp][j]==v[j].begin()->fi) cnt++;
			}
			if(cnt>=2){
				pos=tmp;
				f=1;
				break;
			}
		}
		if(f) for(int i=0;i<3;i++) v[i].erase(v[i].lower_bound({a[pos][i],pos}));
	}
	if(v[0].empty()) cout<<-1;
	else cout<<v[0].begin()->fi+v[1].begin()->fi+v[2].begin()->fi;
}
```

---

### 题解 10：题解：AT_joigsc2022_c チーム戦 (Team Contest)

- 作者：dsj2012（UID 996107）
- 发布时间：2024-08-26 13:27
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/syrm7yz7

# 思路
我们知道想要找到最优的答案那么尽量就要我们的每一线的能力最大。                            
那么我们就可以用优先队列来维护让我们的能力是尽可能大的，但是这道题还有几个限制条件。                
首先对于每一次选出的海狸我们都要保证这只海狸的最大能力值严格大于另外两只。                   
那么我们就要思考几种情况。首先如果有只海狸的另外的能力等于了我们原本定好的那只海狸的能力那么这只海狸就不能选。                   
因为我们每次找的肯定是当前能力值最优的当有一只海狸的并不是最有能力的能力都是第 $1$ 了那么如果我们选他就必定会满足不了条件。                     
如果所有条件都满足了。那么我们就要输出这三种能力的总和并不要再找了毕竟已经是最优了。               
如果找不到那么就要输出 $-1$。                 
# 代码

```cpp
#include<bits/stdc++.h>
using namespace std;
struct pi{
	int val,id;
	bool operator<(const pi x) const{
		return val < x.val;
	}
};
priority_queue<pi> x,y,z;
bool vis[150005];
int a[150005],b[150005],c[150005],n;
int main(){
	cin >> n;
	for(int i = 1 ; i <= n ; i ++){
		cin >> a[i] >> b[i] >> c[i];
		x.push({a[i] , i});
		y.push({b[i] , i});
		z.push({c[i] , i});
	}
	while(!x.empty() && !y.empty() && !z.empty()){
		pi xx = x.top();
		pi yy = y.top();
		pi zz = z.top();
		if(vis[xx.id]){
			x.pop();
			continue;
		}
		if(vis[yy.id]){
			y.pop();
			continue;
		}
		if(vis[zz.id]){
			z.pop();
			continue;
		}
		if(a[yy.id] == xx.val){
			vis[yy.id] = true;
			y.pop();
			continue;
		}
		if(a[zz.id] == xx.val){
			vis[zz.id] = true;
			z.pop();
			continue;
		}
		if(b[xx.id] == yy.val){
			vis[xx.id] = true;
			x.pop();
			continue;
		}
		if(b[zz.id] == yy.val){
			vis[zz.id] = true;
			z.pop();
			continue;
		}
		if(c[xx.id] == zz.val){
			vis[xx.id] = true;
			x.pop();
			continue;
		}
		if(c[yy.id] == zz.val){
			vis[yy.id] = true;
			y.pop();
			continue;
		}
		cout << xx.val + yy.val + zz.val;
		return 0;
	}
	cout << -1;
	return 0;
} 
```

---

### 题解 11：题解：AT_joigsc2022_c チーム戦 (Team Contest)

- 作者：jinfanhao（UID 1059603）
- 发布时间：2024-10-10 12:53
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/eeiyp0g9

利用优先队列来维护每个能力的最大值。\
如果当前的最大值都不属于同一只海狸，就输出。\
否则把重复的元素弹出队列。\
如果队列空了还没有找到，说明没有符合要求的组队，输出无解。

```cpp
#include<bits/stdc++.h>
#define int long long
using namespace std;
const int N=15e4+1;
int n,x[N],y[N],z[N];
bool ok[N];
struct node{
	int key,value;
	bool operator <(const node op) const{
		return value<op.value;
	}
};
priority_queue<node>pq1,pq2,pq3;
signed main(){
	scanf("%lld",&n);
	for(int i=1; i<=n; ++i){
		scanf("%lld%lld%lld",&x[i],&y[i],&z[i]);
		pq1.push({i,x[i]});
		pq2.push({i,y[i]});
		pq3.push({i,z[i]});
	}
	while(pq1.size() && pq2.size() && pq3.size()){
		node now1=pq1.top(),now2=pq2.top(),now3=pq3.top();
		if(ok[now1.key]){
			pq1.pop();
			continue;
		}if(ok[now2.key]){
			pq2.pop();
			continue;
		}if(ok[now3.key]){
			pq3.pop();
			continue;
		}if(x[now2.key]==now1.value){
			ok[now2.key]=true;
			pq2.pop();
			continue;
		}if(x[now3.key]==now1.value){
			ok[now3.key]=true;
			pq3.pop();
			continue;
		}if(y[now1.key]==now2.value){
			ok[now1.key]=true;
			pq1.pop();
			continue;
		}if(y[now3.key]==now2.value){
			ok[now3.key]=true;
			pq3.pop();
			continue;
		}if(z[now1.key]==now3.value){
			ok[now1.key]=true;
			pq1.pop();
			continue;
		}if(z[now2.key]==now3.value){
			ok[now2.key]=true;
			pq2.pop();
			continue;
		}
		printf("%lld",now1.value+now2.value+now3.value);
		return 0;
	}
	printf("-1");
	return 0;
}
```

---

