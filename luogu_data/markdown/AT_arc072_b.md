# AT_arc072_b [ABC059D] Alice&Brown

- 难度：提高+/省选−（difficulty=4）
- 提供者：洛谷
- 时间限制：2000 ms
- 内存限制：262144 KB
- 题目链接：https://www.luogu.com.cn/problem/AT_arc072_b

## 题目描述

Alice 和 Brown 喜欢玩游戏。今天他们想到如下的游戏。

有两堆石子，最开始分别有 $X$ 个和 $Y$ 个石子。Alice 和 Brown 轮流进行以下操作，无法操作的人判负。

- 从其中一堆中取出 $2i$ 个石子，其中有 $i$ 个石子被丢弃，剩下的 $i$ 个石子放到另一堆中。这里，整数 $i$（$1 \leq i$）的取值可以在所选的堆中有足够石子的范围内自由选择。

假设 Alice 先手，且两人都采取最优策略，请判断给定 $X,\ Y$ 时哪个玩家会获胜。

## 输入格式

输入从标准输入以如下格式给出。

> $X$ $Y$

## 输出格式

如果 Alice 获胜，输出 `Alice`；如果 Brown 获胜，输出 `Brown`。

## 样例

### 样例输入 #1

```text
2 1
```

### 样例输出 #1

```text
Brown
```

### 样例输入 #2

```text
5 0
```

### 样例输出 #2

```text
Alice
```

### 样例输入 #3

```text
0 0
```

### 样例输出 #3

```text
Brown
```

### 样例输入 #4

```text
4 8
```

### 样例输出 #4

```text
Alice
```

## 提示

## 限制

- $0 \leq X, Y \leq 10^{18}$

## 样例解释 1

Alice 只能从有 $2$ 个石子的那堆拿走 $2$ 个石子。这样，每堆的石子数就变为了 $0$ 和 $2$。Brown 再拿 $2$ 个石子，堆里变成了 $1$、$0$。此时 Alice 无法再进行操作，因此 Brown 获胜。

由 ChatGPT 5 翻译

## 题解（共 8 篇，已抓取 8 篇）

### 题解 1：AT2400 题解

- 作者：liangbowen（UID 367488）
- 发布时间：2022-09-17 16:30
- 点赞：32
- 原文链接：https://www.luogu.com.cn/article/ejf8yn10

## 前言

[题目传送门！](https://www.luogu.com.cn/problem/AT2400)

[更好的阅读体验？](https://www.cnblogs.com/liangbowen/p/16702856.html)

博弈论真好玩！

## 思路

显然，$\begin{cases}n=0\\m=0\end{cases}\space\begin{cases}n=1\\m=0\end{cases}\space\begin{cases}n=0\\m=1\end{cases}\space\begin{cases}n=1\\m=1\end{cases}\space$时，先手必输。

于是可以猜测，当 $|n - m| \le 1$ 时，先手必输；否则先手必胜。~~然后 AC 了，于是下一题。~~

接下来，证明这个结论是正确的。

当 $|n - m| \le 1$ 时，假设先手从第一堆中取出了 $2x$ 个石子。

根据题目，石子数会变成：$\begin{cases}n^{'} = n - 2x\\m^{'} = m+ x\end{cases}\space$ 这时轮到后手。

此时，后手只需要在 $m^{'}$ 里同样取 $2x$ 个石子即可。由于 $n$ 和 $m$ 差最大为 $1$，所以 $m^{'}$ 一定会大于 $2x$。

那么，石子数会变成：$\begin{cases} n^{''} = n^{'} + x = n - x\\m^{''} = m^{'} - 2x = m - x\end{cases}\space$ 于是 $|n^{''} - m^{''}|$ 同样会小于等于 $1$。

这样每次，先手都会获得 $|n - m| \le 1$ 的石子数。由于每次 $n$ 和 $m$ 都会减少，所以迟早会变成最开始的四种情况之一。

综上，$|n - m| \le 1$ 时先手必败。

那 $|n - m| > 1$ 呢？先手很容易将情况变为 $|n - m| \le 1$，于是现在的后手，变成了上一种情况的先手。

故 $|n - m| > 1$ 时先手必胜。

于是就证毕啦！

## 完整代码

这还需要代码吗？

```cpp
#include <iostream>
#include <cstdio>
#include <cmath>
int main()
{
	long long n, m;
        cin >> n >> m;
	if (abs(n - m) <= 1) puts("Brown");
	else puts("Alice");
	return 0;
}
```

---

### 题解 2：AT2400 [ARC072B] Alice&Brown 题解

- 作者：Anaxagoras（UID 466525）
- 发布时间：2021-11-16 17:21
- 点赞：16
- 原文链接：https://www.luogu.com.cn/article/9vj7syp7

[题目传送门](https://www.luogu.com.cn/problem/AT2400)

题意：

有两堆石子，数量分别为 a b，Alice 先手，在能拿的前提下，每人每次能拿 $ 2n(n\ge1) $ 个石子，求谁最后一次拿。

思路：

如果 $ \left | a-b \right | =1 $，那么 Alice 将会一直遭遇 $ \left | a-b \right | =1 $ 的情况，某次轮到 Alice 时，一堆为 1，另一堆为 0，Alice 败。

如果 $ \left | a-b \right | =0 $，那么在轮到 Brown 时，将会一堆为 3，另一堆为 0，轮到 Alice 时，就会有两堆都是 1 的情况，即 $ \left | a-b \right | =0 $， Alice 败。

其他情况 Alice 都会赢，于是就可以直接 $ \Theta(1) $ 解决，如果 $ \left | a-b \right | \le 1 $， Brown 胜，否则 Alice 胜。

AC Code:

```cpp
#include<iostream>
#include<cstring>
#include<cstdio>
#include<cmath>
#include<algorithm>
using namespace std;
int main()
{
  ios::sync_with_stdio(0);
  cin.tie(0);
  cout.tie(0);
  long long a,b;
  cin>>a>>b;
  if(abs(a-b)<=1)
    cout<<"Brown\n";
  else
    cout<<"Alice\n";
  return 0;
}

```

帮忙点个赞吧！蟹蟹！

---

### 题解 3：题解 AT2400 【[ARC072B] Alice&Brown】

- 作者：Farkas_W（UID 109220）
- 发布时间：2020-12-03 15:52
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ug4476td

$\quad$~~模拟赛考了此题，人均100分~~

$\quad$可以发现有两种状态可以互相转化( $x$，$y$ 为两堆石子的数量)，一种是 $abs(x-y)<=1$ ，可以发现这种情况下要么已经结束游戏，要么转化为 $abs(x-y)>1$，没有其他可能，而对于另一种状态 $abs(x-y)>1$，可以发现这种状态是输不了的，因为一定有一个数大于 $1$，可以发现此时又可以一步操作转化为第一种状态，即 $abs(x-y)<=1$。

$\quad$因为第一种状态没有选择的余地，且有输的可能，只能转化为另外一种状态，第二种状态显然是不会输的，所以当 $Alice$ 初始为第二种状态时，他肯定会选择转化为第一种状态，$Bob$ 没有办法，只能将其转化为第二种状态，这样如此往复，数字越来越小，肯定是 $Bob$ 输，$Alice$ 赢，若 $Alice$ 初始为第一种状态，显然是 $Bob$ 赢，$Alice$ 输。

$\quad$所以只需要判断 $abs(x-y)$ 即可

提供一个 @Quick_Kk 的一个考场神奇思路：

首先设第一堆石头有 $N$ 个，第二堆石头有 $M$ 个，根据题目，可以列得式子：
$$\begin{cases}N-2k \\ M+k\end{cases}$$

$$\begin{cases}N+k \\ M-2k\end{cases}$$

由题可知：想让 $Alice$ 赢不了，当上面的两组式子对应三组情况，分别为

$$\begin{cases}N+k=1 \\ M-2k=0\end{cases}$$
$$\begin{cases}N+k=1 \\ M-2k=1\end{cases}$$
$$\begin{cases}N+k=0 \\ M-2k=1\end{cases}$$
$$和$$
$$\begin{cases}N-2k=1 \\ M+k=0\end{cases}$$
$$\begin{cases}N-2k=1 \\ M+k=1\end{cases}$$
$$\begin{cases}N-2k=0 \\ M+k=1\end{cases}$$

解出可得：$|N-M|<=1$

玄学可得如果第一次不满足这样的条件，那么 $Alice$ 就一定输不了。

~~不会吧，这题也想要代码~~
```cpp
#include<iostream>
#include<cstdio>
#include<cstring>
#include<cmath>
using namespace std;
#define int long long
#define il inline
#define inf 1e18+5
il int read()
{
  int x=0,f=1;char ch=getchar();
  while(!isdigit(ch)&&ch!='-')ch=getchar();
  if(ch=='-')f=-1,ch=getchar();
  while(isdigit(ch))x=(x<<1)+(x<<3)+ch-'0',ch=getchar();
  return x*f;
}
signed main()
{
  int n=read(),m=read();
  if(abs(n-m)<=1)puts("Brown");
  else puts("Alice");
  return 0;
}
```

---

### 题解 4：题解AT2400 [ARC072B] Alice&Brown

- 作者：烟羽灵灵（UID 183954）
- 发布时间：2021-11-06 23:24
- 点赞：5
- 原文链接：https://www.luogu.com.cn/article/ksgsuhu7

结论比较易证的博弈论题。

### 题目分析

先说结论：当 $ |a-b|>1 $ 时先手 Alice 必胜，否则后手 Brown 必胜。

验证发现，结论是对的，但是为什么呢？

我们不妨证明一下。

当 $ |a-b| > 1 $ 时，先手显然可以通过一步操作，把两堆的数量变成 $ |a-b| \leq  1 $，此时相当于转化为 Brown 为先手，$ |a-b|\leq 1 $。

当 $ |a-b| \leq  1 $ 时，先手在一堆中拿掉一些后，后手可以模仿先手在另一堆中拿掉相同的个数，所以最终先手必败。

综上，得证。

### 代码实现
注意```long long```。
```cpp
#include <iostream>
using namespace std;
#define ll long long
ll a,b;
int main(){
    cin>>a>>b;
    if(abs(a-b)>1)
        cout<<"Alice"<<endl;
    else
        cout<<"Brown"<<endl;
    return 0;
    
}
```

---

### 题解 5：题解 AT2400 【Alice&amp;Brown】

- 作者：first_fan（UID 126484）
- 发布时间：2019-07-22 20:35
- 点赞：6
- 原文链接：https://www.luogu.com.cn/article/ob4r3dq3

题意翻译：

>现有两堆石子，Alice和Brown以此进行游戏，规则如下：

>* `Alice先手`，两方分别按照`回合制`取石子

>* 每个人每回合可以任意从任一堆中取出`2的倍数个`石子`（前提是该堆里有这么多石子）`。

>* 当一方`无法进行取石子操作`时视作此方失败。

>现给出石子数量n,m(0≤n,m≤1018)(0≤n,m≤10^{18})(0≤n,m≤1018)，请你输出胜方名称(Alice|Brown)。

一道博弈好题。对于博弈，我的观点一直是：先自己跟自己试试，再暴力搜索打张表，观察输入数据与胜败态的关系，最后据此在线性甚至O(1)的时限内完成。

### 1.和自己试试

（此处可以请读者试试看，了解游戏规则，摸索必胜策略，此处不再赘述）

### 2.暴搜打表

此处仅放上[搜索函数](https://i.loli.net/2019/07/22/5d35b04172eeb92283.png)作为参考，这里是打表的结果（仅0-9，Alice视角）

![](https://i.loli.net/2019/07/22/5d35b1d11b12b87107.png)

发现什么没有？`(n-1,n,n+1) n->lose`

也就是说Alice在两堆石子数之差不超过1的情况下必败。

### 3.写出正解

那么思路就不必细讲了：`读入、作差、判断、输出`均在`O(1)`完成。

```cpp
#include <bits/stdc++.h>
#define ri register int
#define ll long long
using namespace std;

int read()
{
	int num=0;
	int flg=1;
	char c=getchar();
	while(!isdigit(c))
	{
		if(c=='-')
		{
			flg=-1;
		}
		c=getchar();
	}
	while(isdigit(c))
	{
		num=(num<<1)+(num<<3)+(c^48);
		c=getchar();
	}
	return num*flg;
}

int main()
{
	return 0&(int)puts(abs(read()-read())<=1?"Brown":"Alice");
}//主函数一行解决。
```

总结一下：解决此题我们没用到严谨的证明，但是暴力打表帮助我们找到了规律，得到了答案。

---

### 题解 6：AT2400 [ARC072B] Alice&Brown 题解

- 作者：Fishing_Boat（UID 576527）
- 发布时间：2022-08-11 10:22
- 点赞：2
- 原文链接：https://www.luogu.com.cn/article/rp6ok3fq

首先，我们可以得到当石子只剩 $1$、$1$ 或 $1$、$0$，先手方必败，由此我们猜测 $\vert x-y \vert \le 1$ 时 Brown 必胜，否则 Alice 必胜。

- 当 $\vert x-y \vert > 1$ 时，则先手可以通过一次操作变成 $\vert x-y \vert \le 1$。
- 当 $\vert x-y \vert \le 1$ 时，则后手一定可以在一堆中拿走和先手数量一样的石子，知道先手无法再拿。

这样就可以通过 $O(1)$ 解决。

---

### 题解 7：AT2400

- 作者：losed_xdl（UID 710919）
- 发布时间：2022-04-14 21:46
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/tns1fxki

solution
------------
- 结论：$|a-b| \le 1$，`Brown` 胜；否则 `Alice` 胜。

- 证明：

1. 当 $|a-b| \le 1$，先手取多少个，后手就在另一堆取多少个。

2. 当  $|a-b| > 1$，说明 $a$ 和 $b$ 一个奇数一个偶数，先手总能将其取成 $(a,a+1)$ 或 $(b,b+1)$，和第一种情况一样，但是是后手先动，所以是先手赢。

```cpp
#include<bits/stdc++.h>
using namespace std;
int main() {
	long long n, m;
	cin >> n >> m;
	if (abs(n - m) <= 1) cout << "Brown" << endl;
	else cout << "Alice" << endl;
	return 0;
}
```

注意：十年AT一场空，不打endl见祖宗。做AT的题目，一定要打换行。

---

### 题解 8：AT2400

- 作者：Xdl_rp（UID 479325）
- 发布时间：2022-01-18 13:43
- 点赞：0
- 原文链接：https://www.luogu.com.cn/article/pmc7sm1r

设总共有 $a,b$ 两堆.
- 当 $|a-b| \le 1$ 时

	先手取多少个，后手就在另一堆取多少个，
    
    后手必胜。
    
    
- 当 $|a-b| \ge 2$ 时
   
   1. 当 $|a-b|$ 为奇数
   
   		$a$ , $b$ 一定模 $2$ 不同余，
    
    	所以必定一个奇数，一个偶数，
    
    	先手将那一个奇数只需取到另一个偶数 $-1$ 就胜利了，
        或将那个偶数取到另一个奇数 $-1$ 就胜利了。
   
   2. 当 $|a-b|$ 为偶数
   
   		$a$ , $b$ 一定模 $2$ 同余，
         
      必定为两个奇数，或者两个偶数，
      
      先手只需将两个数变成相同的即可。
      
      

```cpp
#include<bits/stdc++.h>
using namespace std;
int main(){
	long long n,m;
    cin>>n>>m;
    if(abs(n-m)<=1) cout<<"Brown";
    else cout<<"Alice";
    return 0;
}
```

---

