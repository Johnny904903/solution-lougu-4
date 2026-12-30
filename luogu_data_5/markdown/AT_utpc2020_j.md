# AT_utpc2020_j Merge and Decrement

- 难度：提高+/省选−（difficulty=5）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_utpc2020_j

## 题目描述

## 题目大意
黑板上写着 $N$ 个整数。第i个整数是 $A_i$。

你可以进行一下操作**任意**次（**一次也不操作**也可以）。

- **操作1**: 选择黑板上写的一个数 $x$，擦除。之后，在黑板上写 $x-1$ 这个数。

- **操作2**: 选择黑板上的两个数 $x$ 和 $y$ ，满足 $|x-y|≤1$ ，擦掉它们，然后写上他们的和。

请问最终能否让 $A$ 数组变成一个由 $M$ 个数 $B_1,B_2,B_3,…,B_N$ 组成的数组 $B$ 。

## 输入格式

本题由 $T$ 组数据。

对于每组数据：

第一行两个整数 $N$ , $M$。

第二行 $N$ 个整数，第 $i$ 个代表 $A_i$ 。

第二行 $M$ 个整数，第 $i$ 个代表 $B_i$ 。

## 输出格式

共 $T$ 行，每行一个字符串 ``Yes`` 或 ``No`` ，代表是否能够达到题意。

## 样例

### 样例输入 #1

```text
3
2 1
5 3
7
2 1
6 2
7
5 3
3 4 3 6 3
3 5 8
```

### 样例输出 #1

```text
Yes
No
Yes
```

## 题解（共 7 篇，已抓取 7 篇）

### 题解 1：题解：AT_utpc2020_j Merge and Decrement

- 作者：stripe_python（UID 928879）
- 发布时间：2026-06-10 15:26
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rgl351av

不会做这种题，是不是可以考虑退役了。

## [AT_utpc2020_j Merge and Decrement](https://www.luogu.com.cn/problem/AT_utpc2020_j)

> 给出两个多重集 $A,B$，大小分别为 $n,m$。你可以任意顺序对 $A$ 执行任意次以下操作：
>
> - 选择 $x \in A$，删除 $x$ 并加入 $x-1$。
> - 选择 $x,y \in A \land |x-y| \le 1$，删除 $x,y$ 并加入 $x+y$。
>
> 判断能否让 $A$ 变成 $B$。
>
> 多测，$\sum n, \sum m \le 2 \times 10^5$，2 秒，1024 MB。

正难则反，考虑从 $B$ 还原回 $A$ 的过程。

考虑二操作的逆操作，即将 $b_i$ 分裂为两数 $x,y$。由于 $|x-y| \le 1$，分裂方式是唯一的 $x=\lfloor \frac{b_i}{2} \rfloor, y = \lceil \frac{b_i}{2} \rceil$。

我们需要对 $B$ 进行恰好 $n-m$ 次分裂操作，得到新的 $B$ 后，将两数组对应匹配，若 $\forall i, a_i \ge b_i$ 则合法。容易说明将 $A,B$ 降序排序即为最优。

记 $a=\max A, b =\max B$，考虑如下贪心策略：

- 若 $a<b$：此时 $a$ 无法匹配 $b$，必须将 $b$ 分裂。
- 若 $a \ge b$：
  - 若 $|A|=|B|$：直接匹配 $a,b$。
  - 若 $|A|>|B|$ 且 $|B|=1$：如果将 $a,b$ 匹配，$A$ 中剩余元素无法处理，所以只能将 $b$ 分裂。
  - 若 $|A|>|B|$ 且 $|B|>1$：此时仍然应当匹配 $a,b$。因为我们必然会执行若干次分裂操作，如果将这些分裂机会留给 $B$ 中剩余元素，就更容易使得 $a_i \ge b_i$。

用大根堆维护 $A,B$ 并执行上述过程，若 $|A|<|B|$ 则判定无解。复杂度 $O(n \log n)$。

```cpp line-numbers
int n, m;
priority_queue<int> a, b;

void _main() {
    cin >> n >> m;
    while (!a.empty()) a.pop();
    while (!b.empty()) b.pop();
    for (int i = 1, x; i <= n; i++) cin >> x, a.emplace(x);
    for (int i = 1, x; i <= m; i++) cin >> x, b.emplace(x);
    while (!a.empty()) {
        if (b.size() > a.size()) return cout << "No\n", void();
        int x = a.top(); a.pop();
        int y = b.top(); b.pop();
        if (x < y || (!a.empty() && b.empty())) 
            a.emplace(x), b.emplace(y / 2), b.emplace((y + 1) / 2);
    }
    cout << "Yes\n";
}
```

---

### 题解 2：题解：AT_utpc2020_j Merge and Decrement

- 作者：_determination_（UID 530468）
- 发布时间：2026-06-25 16:23
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/mdkks7co

电波，哎，电波。正难则反，哎，正难则反。

发现正着做完全不可做，想着倒着做，也就是将 $B$ 中的某个元素 $x$ 分裂为 $\lfloor \frac x 2\rfloor$ 和 $\lceil \frac x 2\rceil$，或者是把 $x$ 变成 $x+1$。

注意到你先加再分裂肯定不优于先分裂再加，也就是说我们的目标变成了把 $B$ 通过 $n-m$ 次分裂操作，让每个 $B$ 中的元素都能找到一个对应的大于等于他的 $A$ 中的元素。

那么自然想到贪心分裂 $B$ 中最大的元素 $x$，如果他小于等于 $A$ 中最大的元素则可以直接匹配，将这两个元素扔掉。当然如果扔掉后 $B$ 没元素了但是 $A$ 还有，就还是要分裂。

如此进行，直到 $B$ 中的元素比 $A$ 中的多爆无解，或者是删干净了爆有解。

[Link.](https://atcoder.jp/contests/utpc2020/submissions/76946316)

---

### 题解 3：题解：AT_utpc2020_j Merge and Decrement

- 作者：CuteSheep128（UID 553501）
- 发布时间：2026-06-25 10:12
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/wcj91669

模拟赛 4h 不会做蓝，我是这个。

考虑到 $B_i$ 如果由两个数的和构成。

那么必然是 $\lfloor\frac{B_i}2\rfloor$ 和 $\lceil\frac {B_i}2\rceil$ 组成。

考虑这样一个转化：

能否让 $B$ 集合进行上述的分裂操作 $N-M$ 次，使得 $A_i$ 和 $B_i$ 按大小顺序排列后，均有 $A_i\ge B_i$。

先考虑 $\max B_i$ 如果比 $\max A_i$ 大显然要这样分裂。

要是小了，通过减一，直接匹配 $\max A_i$。特别地如果 $B_i$ 只有一个了，需要留着，因为会有多的 $A_i$ 没有匹配。

考虑证明正确性：

让 $\max B$ 不去匹配 $\max A$ 不会更优，如果匹配更小的，你会发现剩余的 $B$ 集合中都小于 $\max A$，所以匹配哪一个都无区别。

如果接着拆分 $\max B$，再匹配 $\max A$，完全可以变成先把这一对匹配了，然后将一个小的拆分，得到的 $B$ 更小，所以正确。

```cpp
#include<bits/stdc++.h>
using namespace std;
int n,m,a[100005];
priority_queue<int>q;
void solve(){
	cin>>n>>m;
	for(int i=1;i<=n;i++)cin>>a[i];sort(a+1,a+n+1);
	while(!q.empty())q.pop();
	for(int i=1;i<=m;i++){
		int x;cin>>x;
		q.push(x);
	}
	
	int pos=n;
	while(pos!=0){
		if(pos<q.size()){
			cout<<"No\n";
			return;
		}
		int x=q.top();q.pop();
		if(x<=a[pos]&&(q.size()!=0||pos==1)){
			pos--;
		}else{
			q.push(x>>1);
			q.push((x+1)>>1);
		}
	}
	//if(pos!=0||q.size()!=0)cout<<"No\n";
	cout<<"Yes\n";
}
int main(){
	int T;
	cin>>T;
	while(T--)solve();
	return 0;
}


```

---

### 题解 4：AT_utpc2020_j Merge and Decrement 题解

- 作者：Iris_Aurora（UID 319214）
- 发布时间：2026-06-25 20:24
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/9a4pzycb

> 给定 $n$ 个整数 $a_1\sim a_n$。
>
> 你可以进行以下操作任意次：
>
> - 选择一个整数 $x\to x-1$。
> - 选择两个整数 $x,y$，满足 $|x-y|\le 1$，将 $x,y$ 合并为 $x+y$。
>
> 问能否让这 $n$ 个整数变成 $m$ 个整数 $b_1\sim b_m$。
>
> $1\le T\le 10^5,1\le m\le n\le 10^5,1\le a_i,b_i\le 10^9$。

发现刻画 $a$ 变化到 $b$ 是困难的，考虑刻画从 $b$ 的逆变化。

我们希望把 $m$ 个数分裂为 $n$ 个且这 $n$ 个数尽量小，当对应的 $a_i$ 均 $\ge b_i$ 时，可以直接用 $-1$ 操作变为 $b$。

发现对于 $b_i$，他一次分裂会分裂为 $\lfloor\frac{b_i}{2}\rfloor$ 和 $\lceil\frac{b_i}{2}\rceil$，且这是它用一次分裂能分裂出的最小数，显然是最优的。

于是我们把 $a_i$ **从大到小**排序，尝试匹配当前最大的 $b_i$，若可以匹配则将这一对数一起扔掉，否则分裂 $b_i$，如果未匹配的 $b_i$ 的个数多于剩余 $a_i$ 个数那么无解。

注意如果最后剩下一个 $b_i$，但是剩余 $>1$ 个 $a_i$，其实是有解的，选择分裂而非匹配。

时间复杂度 $\mathcal{O}(n\log n)$。

```c++
#include<bits/stdc++.h>
#define FL(i,a,b) for(int i=(a);i<=(b);i++)
#define FR(i,a,b) for(int i=(a);i>=(b);i--)
#define ll long long
using namespace std;
const int MAXN = 1e5 + 10;

int n,m;
int a[MAXN],b[MAXN];
priority_queue<int>q;
bool fg;

int main(){
	int Num;
	scanf("%d",&Num);
	while(Num--){
		scanf("%d%d",&n,&m),fg=1;
		while(!q.empty()) q.pop();
		FL(i,1,n) scanf("%d",&a[i]);
		sort(a+1,a+n+1,greater<int>());
		FL(i,1,m) scanf("%d",&b[i]),q.push(b[i]);
		int j=1;
		while(!q.empty()){
			if((int)q.size()>n-j+1){
				fg=0;
				break;
			}
			if(j<=n&&((int)q.size()>1||((int)q.size()==1&&j==n))&&a[j]>=q.top()) j++,q.pop();
			else{
				int x=q.top();
				q.pop();
				q.push(x/2),q.push((x+1)/2);
			}
		}
		puts(fg?"Yes":"No");
	}
}
```

---

### 题解 5：题解：AT_utpc2020_j Merge and Decrement

- 作者：ty_mxzhn（UID 768195）
- 发布时间：2026-06-10 19:41
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/bs5349ut

这个合并操作 $|x-y|\le1$ 非常怪，这题难点就在于觉察到这点。

考虑倒着做，一个数会被分裂，分裂的结果是固定的。一个数还可以被 $+1$。最后要得到 $a$。

发现先 $+1$ 再分裂不优，那么先分裂，分裂完匹配 $a$，要求对应位置 $b_i\le a_i$ 即可。

考虑两个序列的最大值，如果 $\max b_i>\max a_i$，则最大数一定要分裂，那现在就分裂。否则如果 $\max b_i\le \max a_i$，发现如果这个数不匹配上 $\max a_i$ 就不优，直接匹配上。

但有一个特殊情况：如果匹配完最后一个以后发现还剩下一些 $a$ 没被匹配上，极端情况，有很多 $a=1$，那么这时候是不能直接匹配上最后一个的然后下班的，应该分裂一下再决策。容易发现让这个数分裂也是符合贪心利益的。

复杂度单 log。

:::info[代码]
```cpp
#include <bits/stdc++.h>
using namespace std;

int T,n,m;
int a[100007],b[100007];
priority_queue<int> q;
void subt(){
	cin>>n>>m;
	for(int i=1;i<=n;i++) cin>>a[i];
	sort(a+1,a+n+1);
	while(!q.empty()) q.pop();
	for(int i=1;i<=m;i++) cin>>b[i],q.push(b[i]);
	int p=n;
	while(p>0&&!q.empty()){
		int u=q.top();
		q.pop();
		if(u>a[p]||(q.size()==0&&p>1)){
			q.push(u/2);
			q.push((u+1)/2);
		}else p--;
	}
	if(!q.empty()) cout<<"No"<<endl;
	else cout<<"Yes"<<endl;
}
signed main(){
	ios::sync_with_stdio(0),cin.tie(0),cout.tie(0);
	cin>>T;
	while(T--) subt();
	return 0;
}
```
:::

---

### 题解 6：题解：AT_utpc2020_j Merge and Decrement

- 作者：happybob（UID 332914）
- 发布时间：2026-06-10 17:00
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/8ckp4bxn

直接做很困难。考虑将操作 $2$ 改为选择某个 $b_i$，将其分裂为 $\lfloor \dfrac{b_i}{2} \rfloor$ 与 $\lceil \dfrac{b_i}{2} \rceil$。进行 $n-m$ 次操作，最终每个 $a_i$ 匹配一个 $b_j$，要求 $a_i \geq b_j$，也就是将 $a,b$ 从小到大排序后有 $a_i \geq b_i$。

每次取出 $a,b$ 中最大的数 $m_a,m_b$。如果 $m_a \geq m_b$ 并且 $b$ 现在大小至少为 $2$ 或者 $a,b$ 大小均为 $1$，就删去 $m_a,m_b$，否则将 $m_b$ 进行分裂。复杂度 $O(n \log n)$。

---

### 题解 7：题解：AT_utpc2020_j Merge and Decrement

- 作者：MaiJingYao666（UID 736024）
- 发布时间：2026-06-10 09:46
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/dbxes1l7

## $\texttt{sOlUtIoN oF AT utpc2020 j Merge and Decrement}$  
感觉就是对一堆贪心进行补丁。  

首先合并次数是固定是 $n-m$ 次的。

首先我们可能会想对排序后相邻的 $a_i$ 合并，因为 $a_i$ 希望尽量大，但是会有这样的问题：
```
4 2
3 3 4 4
7 7
```
注意到如果下面改成 `6 8` 那又是不一样的 $a$ 的操作次序，所以感觉可能从 $b$ 入手。  

那么可以把操作改写为：
- $b_i$ 可以加一；
- $b_i$ 可以分裂成 $\lceil \frac{b_i}{2}\rceil$ 和 $\lfloor \frac{b_i}{2}\rfloor$。

为什么这样的分裂是对的，因为 $b_i$ 可以加，所以做成更小的应该是不劣的。同理分裂次数是 $n-m$。  

于是我们从大到小对 $b_i$ 分裂，如果存在 $a_i$ 比 $b_i$ 大，那么一起消掉。为什么对的，因为你最大的都不选，你更小的选肯定不优。否则分裂，判断一下分裂次数就可以。  

但是遂发现一个问题，有可能你用完了 $b$ 但是 $a$ 没用完，这时候不一定是对的，比如：
```
2 1
1 100
99
```
那么应该是 `No` 的。  

但是我们发现只需要对最小的（最后一个）$b_i$ 进行分裂，直到用完 $a_i$。正确性感觉很感性，如果你的 $b_i$ 是 $1$，那么其他加起来肯定可以，否则你肯定希望分裂出来尽量小，所以只需要最小的去分裂就可以了。
### AC 代码  
```cpp
#include<bits/stdc++.h>
using namespace std;
const int N=1e5+50;
int T,n,m;
int a[N],b[N];
priority_queue<int> pq,pq2;
inline void solve(){
	cin>>n>>m;
	while(pq.size()) pq.pop();
	while(pq2.size()) pq2.pop();
	for(int i=1;i<=n;i++){
		cin>>a[i];
		pq2.push(a[i]);
	}
	for(int i=1;i<=m;i++){
		cin>>b[i];
		pq.push(b[i]);
	}
	int times=n-m;
	while(pq.size() && pq2.size()){
		int x=pq.top(),y=pq2.top();
		if(y<x || pq.size()==1){
			if(pq.size()==1 && x==1){
				cout<<"Yes\n";
				return;
			}
			if(pq.size()==1 && pq2.size()==1 && x<=y){
				cout<<"Yes\n";
				return;
			}
			pq.pop();
			pq.push(x/2);
			pq.push(x-x/2);
			times--;
			if(times<0){
				cout<<"No\n";
				return;
			}
		}
		else{
			pq.pop();
			pq2.pop();
		}
	}
	cout<<"Yes\n";
}
int main(){
	ios::sync_with_stdio(0);
	cin.tie(0);
	cout.tie(0);
	cin>>T;
	while(T--){
		solve();
	}
}
```

---

