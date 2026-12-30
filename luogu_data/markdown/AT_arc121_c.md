# AT_arc121_c [ARC121C] Odd Even Sort

- 难度：提高+/省选−（difficulty=4）
- 标签：贪心, 枚举, 排序, 构造
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：1048576 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc121_c

## 题目描述

给定一个由 $ (1,2,\ldots,N) $ 组成的排列 $ p $。初始时，$ p $ 的第 $ n $ 项为 $ p_n $。

你的目标是在不超过 $ N^2 $ 次 *操作* 内将 $ p $ 排成升序。你可以通过如下方式对 $ p $ 进行操作：

- 在第奇数次操作时，你可以选择 $ 1 $ 到 $ N-1 $ 之间的**奇数** $ n $，并交换 $ p_n $ 和 $ p_{n+1} $。
- 在第偶数次操作时，你可以选择 $ 2 $ 到 $ N-1 $ 之间的**偶数** $ n $，并交换 $ p_n $ 和 $ p_{n+1} $。

在本题的限制下，总是可以实现目标。请给出一种满足条件的操作序列。

有 $ T $ 组测试数据，请分别输出每组的答案。

## 输入格式

输入通过标准输入给出，格式如下：

> $ T $  
> $\mathrm{case}_1$  
> $\vdots$  
> $\mathrm{case}_T$

每组测试数据格式如下：

> $ N $ $ p_1 $ $\cdots$ $ p_N $

## 输出格式

对于每组测试数据，按输入顺序输出如下格式的答案：

> $ M $ $ a_1 $ $\cdots$ $ a_M $

$ M $ 表示操作序列的长度，$ a_i $ 表示第 $ i $ 次操作选择的整数。

只要输出的操作序列能使每组测试数据的 $ p $ 排成升序，即为正确答案。

## 样例

### 样例输入 #1

```text
2
5
2 1 3 5 4
2
1 2
```

### 样例输出 #1

```text
2
1 4
0
```

## 提示

### 限制

- 所有输入均为整数。
- $ 1 \leq T \leq 250 $
- $ 2 \leq N \leq 500 $
- $ 1 \leq p_i \leq N $
- $ p $ 是 $ (1,2,\ldots,N) $ 的一个排列。
- 单个输入文件中所有 $ N $ 的总和不超过 $ 500 $。

### 样例解释 1

- 对于第 1 组测试数据：  
  - 第 1 次操作选择 $ 1 $，此时 $ p $ 变为 $ (1,2,3,5,4) $。
  - 第 2 次操作选择 $ 4 $，此时 $ p $ 变为 $ (1,2,3,4,5) $。
  - $(1,4)$ 是一个合法的操作序列，但 $(4,1)$ 不是。
  - 也可以不进行任何操作，并且不要求操作次数最少。

由 ChatGPT 4.1 翻译

## 题解（共 6 篇，已抓取 6 篇）

### 题解 1：AT_arc121_c

- 作者：lmy_2011（UID 662413）
- 发布时间：2023-12-04 20:28
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/u1pcicmu

因为我们完全可以进行最多 $n^2$ 次操作，方法明显可以模拟。

题目中的交换位置我们可以理解交换 $(p_i,p_{i+1})$，至于偶数和奇数，根本不需多管，那我们可以使用类似冒泡排序的操作，将两个位置之间每次交换，再统一循环答案。

但如果我给出一个数对：$[1,2,5,7,16,37,11]$，此时，我们已经来到了第 $7$ 步（这是个奇数步），而要交换的却正是为偶数下标的 $37$ 和 $11$，那我们就得多费步数了。

### 解决方案
我们可以维护一个下标 $cur$，而他一直处于与当前步数的奇偶性相反的位置，这样我们就可以避免浪费 $2$ 步，出现错误。

细节在代码里有注释：
```cpp
void dfs(int cur)//维护下标 
{
    if(cur == n - 2)//当前下标可以进行操作 
	{
        while(!(temp[n - 2] < temp[n - 1] && temp[n - 1] < temp[n]))
		{
			if(nxt != 0)//下一个下标 
			{
				swap(temp[pos1], temp[pos1 + 1]);//“pos1”为奇数 
				ans.push_back(pos1);//定义一个向量，将每一次的位置键入 
			}
			else
			{
				swap(temp[pos2], temp[pos2 + 1]);//“pos2”为偶数 
				ans.push_back(pos2);
			}
            nxt ^= 1;//位运算操作，维护奇偶性 
        }
        return;
    }
	int i = cur; 
	if(temp[i] == cur)
	{
       	if(i == cur)
		{
			dfs(cur + 1);
			return;
		}
        else if(i % 2 == nxt)
		{
           	if(i == n)
			{
           		swap(temp[n - 2], temp[n - 1]);//注意每次要交换，不然每次都是重复在做 
				ans.push_back(n - 2);
           		nxt ^= 1;
			}
			else
			{
				swap(temp[i], temp[i + 1]);
				ans.push_back(i);
            	swap(temp[i - 1], temp[i]);
				ans.push_back(i - 1);
	           	i ++;//这一步很关键，因为当前nxt的奇偶性正确，需要+1 
			}
        }
        for(int j = i - 1; j >= cur; j --)
		{
            swap(temp[j], temp[j + 1]);
            ans.push_back(j);
			nxt ^= 1;
        }
        dfs(cur + 1);
        return;
    }
	}
	return;
}
```

---

### 题解 2：[ARC121C] Odd Even Sort题解

- 作者：promise_（UID 379146）
- 发布时间：2023-10-19 18:25
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/2rpeou5h

## 题意
给定一个长度为 $n$ 的序列 $a$，你需要在 $n^2$ 的操作数内把序列变为升序

对于奇数次操作，交换 $a_q$ 与 $a_{q+1}$（ $q$ 为奇数）。

对于奇数次操作，交换 $a_q$ 与 $a_{q+1}$（ $q$ 为偶数）。

## 思路

由于 $n^2$ 次的操作放的很宽，我们不妨考虑一种类似冒泡排序的暴力思路。

首先，根据题意，操作位置要么是奇数位，要么是偶数位。不妨先扫一遍排列中的奇数位置和偶数位置。

对于奇数位置上的元素，我们可以考虑遍历整个奇数的范围，每次选取两个相邻的奇数位置，如果它们的元素不满足升序关系，则交换它们。这样可以保证奇数位置上的元素满足升序关系。

偶数同理。

---

### 题解 3：题解：AT_arc121_c [ARC121C] Odd Even Sort

- 作者：incra（UID 463956）
- 发布时间：2025-03-17 14:36
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/uhg3g66v

[也许更好的阅读体验？](https://www.cnblogs.com/incra/p/18776818)
### Sol
机房大佬 @wmrqwq 讲了这题，感觉实现很巧妙，遂来写篇题解。

不难发现 $n\le 3$ 一定有解，这对后面做法很有帮助。

本人的思路是把 $1\sim 3$ 移到前三个，然后后面可以冒泡排序，对于奇偶不符的可以在前面消耗一次操作。

但是这种做法有个瑕疵：就是 $n$ 较小的时候不方便实现。

注意到从 $n$ 到 $4$ 每一个按序移到答案的位置一定同样满足条件。考虑如何处理奇偶不符的问题：直接在 $1\sim 4$ 中选择一个下标交换，不难发现一定能找到一个下标满足条件。

更多细节可以看看代码，感谢 @wmrqwq 对本人写代码的帮助！
### Code
```cpp
#include <bits/stdc++.h>
#define x first
#define y second
#define pb push_back
#define pf push_front
#define desktop "C:\\Users\\incra\\Desktop\\"
#define IOS ios :: sync_with_stdio (false),cin.tie (0),cout.tie (0)
using namespace std;
typedef long long LL;
typedef unsigned long long ULL;
typedef pair <int,int> PII;
const int dx[] = {1,0,-1,0},dy[] = {0,-1,0,1};
template <typename T1,typename T2> bool tomax (T1 &x,T2 y) {
	if (y > x) return x = y,true;
	return false;
}
template <typename T1,typename T2> bool tomin (T1 &x,T2 y) {
	if (y < x) return x = y,true;
	return false;
}
LL power (LL a,LL b,LL p) {
	LL ans = 1;
	while (b) {
		if (b & 1) ans = ans * a % p;
		a = a * a % p;
		b >>= 1;
	}
	return ans;
}
int fastio = (IOS,0);
#define endl '\n'
#define puts(s) cout << (s) << endl
const int N = 510;
int n;
int a[N],b[N];
vector <int> ans;
void opt (int x) {
	swap (a[x],a[x + 1]);
	swap (b[a[x]],b[a[x + 1]]);
	ans.pb (x);
}
void solve (int tmp) {
	while (1) {
		bool f = 1;
		for (int i = 1;i <= 3;i++) f &= a[i] == i;
		if (f) break;
		if (!tmp) opt (2);
		else opt (1);
		tmp ^= 1;
	}
}
void mian () {
	ans.clear ();
	cin >> n;
	for (int i = 1;i <= n;i++) cin >> a[i],b[a[i]] = i;
	if (n == 1) {
		puts ("0");
		return ;
	}
	if (n == 2) {
		if (a[1] > a[2]) puts ("1\n1");
		else puts ("0");
		return ;
	}
	if (n == 3) {
		solve (1);
		cout << ans.size () << endl;
		for (int i : ans) cout << i << ' ';
		cout << endl;
		return ;
	}
	int tmp = 1;
	for (int i = n;i >= 4;i--) {
		if (b[i] % 2 == tmp) {
			for (int j = b[i];j <= i - 1;j++) opt (j),tmp ^= 1;
			continue;
		}
		if (tmp) {
			if (a[1] != i && a[2] != i) opt (1);
			else opt (3);
		}
		else {
			if (a[2] != i && a[3] != i) opt (2);
			else opt (4);
		}
		tmp ^= 1;
		for (int j = b[i];j <= i - 1;j++) opt (j),tmp ^= 1;
	}
	solve (tmp);
	cout << ans.size () << endl;
	for (int i : ans) cout << i << ' ';
	cout << endl;
}
int main () {
	int T = 1;
	cin >> T;
	while (T--) mian ();
	return 0;
}
```

---

### 题解 4：题解：AT_arc121_c [ARC121C] Odd Even Sort

- 作者：Yuneko（UID 820056）
- 发布时间：2025-03-17 14:14
- 点赞：1
- 原文链接：https://www.luogu.com.cn/article/yz199552

# 题目链接

[AT_arc121_c [ARC121C] Odd Even Sort](https://www.luogu.com.cn/problem/AT_arc121_c)

# 解题思路

首先特判 $n \le 3$ 的情况，这部分直接模拟即可，略过。

对于 $n > 3$ 的情况，我们直接把 $4 \sim n$ 这些数字移到后缀，这里次数是 $\displaystyle\frac{n \times (n+1)}{2}$ 级别的，直接分讨奇偶即可，考虑如何**有效的跳过**一次操作，直接找对当前操作的**没有影响**的可操作的下标最小的数字进行一次多余操作即可。

至于前 $3$ 个数字，参考 $n = 3$ 的情况即可。

# 参考代码

```cpp
ll n;
ll a[100010];
ll b[100010];
ll pd;
ll A[100010];
vector<ll>ans;
void swp(ll x)
{
    swap(a[x],a[x+1]);
    swap(b[a[x]],b[a[x+1]]);
    ans.pb(x);
}
void sol3(ll l,ll r,ll pd)
{
    while(a[l]>a[l+1] || a[l+1]>a[l+2])
    {
        if(l%2==pd)
            swp(l);
        else
            swp(l+1);
        pd^=1;
//        forl(i,1,n)
//            cout<<a[i]<<' ';
//        cout<<endl;
    }
}
void print()
{
    cout<<ans.size()<<endl;
    for(auto i:ans)
        cout<<i<<' ';
    cout<<endl;
    for(auto i:ans)
        swap(A[i],A[i+1]);
    forl(i,1,n)
        if(A[i]!=i)
        {
            cout<<"Wrong Answer!\n";
            return ;
        }
}
/*

*/
void _clear(){}
void solve()
{
    _clear();
    cin>>n;
    forl(i,1,n)
        cin>>a[i],
        A[i]=a[i],
        b[a[i]]=i;
    if(n==1)
    {
        cout<<0<<endl;
        return ;
    }
    forl(i,1,n)
    {
        if(a[i]!=i)
            break;
        if(a[i]==n)
        {
            cout<<0<<endl<<endl;
            return ;
        }
    }
    ans.clear();
    if(n==2)
    {
        cout<<1<<endl;
        cout<<1<<endl;
        return ;
    }
    pd=1;
    if(n==3)
    {
        sol3(1,3,1);
        print();
        return ;
    }
    forr(i,n,4)
    {
        if(b[i]%2==pd)
            forl(j,b[i],i-1)
                pd^=1,
                swp(j);
        else
        {
            if(pd)
            {
                if(a[1]!=i && a[2]!=i)
                    swp(1);
                else
                    swp(3);
            }
            else
            {
                if(a[2]!=i && a[3]!=i)
                    swp(2);
                else
                    swp(4);
            }
            pd^=1;
            forl(j,b[i],i-1)
                pd^=1,
                swp(j);
        }
    }
    sol3(1,3,pd);
    print();
}
```

---

### 题解 5：AT_arc121_c

- 作者：_luanyi_（UID 300313）
- 发布时间：2024-08-23 14:31
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/j3jeqb4v

发现 $n$ 很小，$n^2$ 的操作次数很宽，因此直觉上来讲可以乱搞来做。

在众多排序算法中选择一个，那就选择排序吧。

具体地，从大到小依次给数尝试往右移，以试图让它能移到他最终要在的位置。

设这一次操作的操作编号奇偶性为 $c\in\{0,1\}$，当前轮到的数下标为 $i$。

当 $i\bmod 2=c$ 时，显然可以直接移动。重点在 $i\bmod 2\neq c$ 的情况。

在这种情况下，我们尝试浪费这一次操作，若能不太改变局面，那么下一个操作就变成了 $i\bmod 2=c$ 的操作，就可以将当前的数向右移以靠近目标。

怎么浪费呢？一个比较简单的想法是试图操作最左边几个位置，因为这几个位置一定是在右边所有位置都已经归为后才需要去处理的，因此在右边没怎么搞好时我们并不关心最左边那几个位置长什么样。

一个简单的实现流程如下：

- 若 $c=1$：若 $i=2$ 则操作位置 $3$，否则操作位置 $1$。注意到这里在 $n=3$ 的时候只能操作 $1$，需要特判。
- 若 $c=0$：发现如果只操作 $2$ 会导致死循环（比如对于 $4,3,1,2$）。因此可以构造操作序列：操作 $2$，再操作 $1$，再操作 $2$。其他合理的操作方法也是可以的，这里连续三次看似无厘头的操作是为了防止死循环。~~为什么是先 2 再 1 再 2 呢？实际上是我这么写了之后发现某样例不会死循环了之后交上去直接过了。~~

然后如果不死循环的话正确性就是对的了。

实践是检验真理的唯一标准，交上去没有死循环，那就过了吧。

```cpp
const int maxn = 200200;
int n, a[maxn], c;
vector <int> ansl;
void work (int i) {
	c ^= 1; swap (a[i], a[i+1]); ansl.pb (i);
}
void solve () {
	cin >> n;
	fq (i, 1, n) cin >> a[i];
	ansl.clear ();
	c = 1;
	while (1) {
		bool flg = 1;
		for (int i = 1; i < n; i++) if (a[i] > a[i + 1]) {flg = 0; break;}
		if (flg) break;
		int x = n; while (a[x] == x) --x;
		int j = 1; while (a[j] != x) ++j;
		if ((j & 1) == c) {work (j); continue;}
		if (c == 1) {
			if (j == 2) {work (n == 3 ? 1 : 3); continue;}
			work (1);
		} else {
			work (2); work (1); work (2);
		}
	}
	cout << ansl.size () << endl;
	for (auto i : ansl) cout << i << ' '; cout << endl;
}
```

注意到复杂度大概是 $O(n^3)$ 规模，因此不优化是不会超时的。

---

### 题解 6：[ARC121C] Odd Even Sort 题解

- 作者：wzt2012（UID 805812）
- 发布时间：2023-09-05 19:17
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/15bd3xka

### 题目概述

有一个长度为 $n$ 的排列，要求通过 $n^2$ 次操作把他变成 $1,2\dots n$ 的排列：

- 奇数次操作可以操作奇数位置 $x$，即交换 $p[x],p[x+1]$

- 偶数次操作可以操作偶数位置 $x$，即交换 $p[x],p[x+1]$


$n\le 500$

### 解题方法

$n^2$ 次操作这么宽松，可以考虑一下一次把 $1,2,3\dots $ 换到第一个位置，第二个位置，第三个位置 $\dots $

看上去交换是很容易的，如果目标数字在奇数位置，现在操作也在奇数位置怎么办？这就涉及了浪费步数的问题，递归到 $n=3$ 的情况是可以特判的，那么我们考虑 $n>3$ 的情况。

可以直接操作目标数字，再操作初始目标数字位置的前一位浪费步数，那么现在奇偶性就对得上了，直接往前一直操作就行。注意如果目标数字在 $n$ 这个位置，就操作 $n - 2$ 浪费步数即可。

对于 $n=3$ 一直无脑乱换，可以证明有限步内达到答案状态。

### 参考代码

```
#include<bits/stdc++.h>
using namespace std;
const int M = 505;
int read(){
	int x = 0;
	int f = 1;
	char c;
	while((c = getchar()) < '0' || c > '9'){
		if(c == '-') f = -1;
	}
	while(c >= '0' && c <= '9'){
		x = (x << 3) + (x << 1) + (c ^ 48);
		c = getchar();
	}
	return x * f;
}
int T, n, nw, f, ji, ou, p[M];
vector<int> ans;
void work(int &nw){
    if(nw){
		swap(p[ji], p[ji + 1]);
		ans.push_back(ji);
	}else{
		swap(p[ou], p[ou + 1]);
		ans.push_back(ou);
	}
    nw ^= 1;
}
void solve(int x){
    if(x == n - 2){
        while(!(p[n - 2] < p[n - 1] && p[n - 1] < p[n])){
			if(nw){
				swap(p[ji], p[ji + 1]);
				ans.push_back(ji);
			}else{
				swap(p[ou], p[ou + 1]);
				ans.push_back(ou);
			}
            nw ^= 1;
        }
        return;
    }
    for(int i = x; i <= n; i ++)
        if(p[i] == x){
        	if(i == x){
				solve(x + 1);
				return;
			}
            if(i % 2 == nw){
            	if(i == n){
            		swap(p[n - 2], p[n - 1]);
					ans.push_back(n - 2);
            		nw ^= 1;
				}else{
					swap(p[i], p[i + 1]);
					ans.push_back(i);
	            	swap(p[i - 1], p[i]);
					ans.push_back(i - 1);
	            	i ++;
				}
            }
            for(int j = i - 1; j >= x; j --){
                swap(p[j], p[j + 1]);
                ans.push_back(j);
				nw ^= 1;
            }
            solve(x + 1);
            return;
        }
}
signed main(){
    T = read();
    while(T --){
        n = read();
		ans.clear();
		nw = 1;
        if(n % 2 == 0){
        	ji = n - 1;
			ou = n - 2;
		}else{
			ji = n - 2;
			ou = n - 1;
		}
        for(int i = 1; i <= n; i ++) p[i] = read();
        if(n == 2){
            if(p[1] == 1) puts("0\n");
            else printf("1\n1\n");
            continue;
        }
        solve(1);
        printf("%d\n", ans.size());
        for(int i = 0; i < ans.size(); i ++) printf("%d ", ans[i]);
        puts("");
    }
    return 0;
}


```

---

